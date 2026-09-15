from pathlib import Path
import csv, math, statistics
from collections import defaultdict
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def read_csv(name):
    with (DATA / f"{name}.csv").open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def num(v):
    s = "" if v is None else str(v).strip().replace(",", "").replace("$", "")
    if not s:
        return 0.0
    try:
        return float(s)
    except ValueError:
        return 0.0

def truthy(v):
    return str(v).strip().upper() in {"TRUE", "YES", "1"}

def safe_div(a, b):
    return a / b if b else 0.0

def pearson(xs, ys):
    mx, my = statistics.mean(xs), statistics.mean(ys)
    n = sum((a-mx)*(b-my) for a,b in zip(xs,ys))
    d = math.sqrt(sum((a-mx)**2 for a in xs) * sum((b-my)**2 for b in ys))
    return safe_div(n, d)

def rankdata(values):
    indexed = sorted(enumerate(values), key=lambda t: t[1])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(indexed):
        j = i
        while j + 1 < len(indexed) and indexed[j+1][1] == indexed[i][1]:
            j += 1
        avg = (i + j + 2) / 2
        for k in range(i, j+1):
            ranks[indexed[k][0]] = avg
        i = j + 1
    return ranks

projects = read_csv("projects")
countries = read_csv("countries")
entities = read_csv("entities")
readiness = read_csv("readiness")

project_total = sum(num(r["FA Financing"]) for r in projects)
country_total = sum(num(r["FA Financing $"]) for r in countries)
entity_total = sum(num(r["FA Financing"]) for r in entities)
readiness_total = sum(num(r["Financing"]) for r in readiness)
approved_total = sum(num(r["# Approved"]) for r in entities)

country_sorted = sorted(countries, key=lambda r: num(r["FA Financing $"]), reverse=True)
entity_sorted = sorted(entities, key=lambda r: num(r["FA Financing"]), reverse=True)

def top_share(rows, col, n):
    total = sum(num(r[col]) for r in rows)
    return safe_div(sum(num(r[col]) for r in rows[:n]), total)

print("Q1 — Funding concentration")
print(f"Top 10 countries: {top_share(country_sorted, 'FA Financing $', 10):.1%}")
print(f"Top 20 countries: {top_share(country_sorted, 'FA Financing $', 20):.1%}")
print(f"Top 10 entities: {top_share(entity_sorted, 'FA Financing', 10):.1%}")

size_stats = defaultdict(lambda: {"count":0, "financing":0.0})
for r in projects:
    k = (r["Project Size"] or "Unknown").strip() or "Unknown"
    size_stats[k]["count"] += 1
    size_stats[k]["financing"] += num(r["FA Financing"])

print("\nQ2 — Project count vs financing")
for k in ["Micro","Small","Medium","Large"]:
    if k in size_stats:
        print(f"{k}: {size_stats[k]['count']/len(projects):.1%} of projects; "
              f"{size_stats[k]['financing']/project_total:.1%} of financing")

def group_stats(field):
    out = {}
    for flag in (True, False):
        rows = [r for r in countries if truthy(r[field]) == flag]
        fa = sum(num(r["# FA"]) for r in rows)
        rp = sum(num(r["# RP"]) for r in rows)
        fin = sum(num(r["FA Financing $"]) for r in rows)
        out[flag] = {
            "countries": len(rows),
            "fa_per_country": safe_div(fa,len(rows)),
            "rp_per_country": safe_div(rp,len(rows)),
            "financing_per_fa": safe_div(fin,fa),
        }
    return out

ldc = group_stats("LDCs")
sids = group_stats("SIDS")
print("\nQ3 — Vulnerable-country coverage")
print(f"LDC: {ldc[True]['fa_per_country']:.2f} FAs/country; ${ldc[True]['financing_per_fa']/1e6:.1f}M/FA")
print(f"Non-LDC: {ldc[False]['fa_per_country']:.2f} FAs/country; ${ldc[False]['financing_per_fa']/1e6:.1f}M/FA")
print(f"SIDS: {sids[True]['rp_per_country']:.2f} RPs/country; {sids[True]['fa_per_country']:.2f} FAs/country")
print(f"Non-SIDS: {sids[False]['rp_per_country']:.2f} RPs/country; {sids[False]['fa_per_country']:.2f} FAs/country")

entity_type = defaultdict(lambda: {"entities":0,"approved":0.0,"financing":0.0})
for r in entities:
    k = (r["Type"] or "Unknown").strip() or "Unknown"
    entity_type[k]["entities"] += 1
    entity_type[k]["approved"] += num(r["# Approved"])
    entity_type[k]["financing"] += num(r["FA Financing"])

print("\nQ4 — Entity delivery structure")
for k in ["International","Regional","National"]:
    if k in entity_type:
        print(f"{k}: {entity_type[k]['entities']/len(entities):.1%} of entities; "
              f"{entity_type[k]['approved']/approved_total:.1%} of approved activities; "
              f"{entity_type[k]['financing']/entity_total:.1%} of financing")
zero = sum(num(r["# Approved"]) == 0 for r in entities)
print(f"Entities with # Approved = 0: {zero}/{len(entities)} ({zero/len(entities):.1%})")

rp = [num(r["# RP"]) for r in countries]
fa = [num(r["# FA"]) for r in countries]
pr = pearson(rp,fa)
sr = pearson(rankdata(rp),rankdata(fa))
print("\nQ5 — Readiness and funded activities")
print(f"Pearson r = {pr:.2f}")
print(f"Spearman rho = {sr:.2f}")
print("Interpretation: moderate positive association, not evidence of causation.")

# Charts
running = 0.0
cum = []
for i, r in enumerate(country_sorted, 1):
    running += num(r["FA Financing $"])
    cum.append((i, safe_div(running,country_total)*100))
plt.figure(figsize=(8.5,5))
plt.plot([a for a,_ in cum],[b for _,b in cum])
plt.xlabel("Number of countries, ranked by FA financing")
plt.ylabel("Cumulative share of financing (%)")
plt.title("Country-Level Financing Concentration")
plt.grid(True,alpha=0.25)
plt.tight_layout()
plt.savefig(OUT/"01_country_concentration.png",dpi=180)
plt.close()

sizes = [k for k in ["Micro","Small","Medium","Large"] if k in size_stats]
pos = list(range(len(sizes)))
w = 0.36
plt.figure(figsize=(8.5,5))
plt.bar([p-w/2 for p in pos],[size_stats[k]["count"]/len(projects)*100 for k in sizes],width=w,label="Share of projects")
plt.bar([p+w/2 for p in pos],[size_stats[k]["financing"]/project_total*100 for k in sizes],width=w,label="Share of financing")
plt.xticks(pos,sizes)
plt.ylabel("Share (%)")
plt.title("Project Count vs Financing Share by Project Size")
plt.legend()
plt.tight_layout()
plt.savefig(OUT/"02_project_size_count_vs_financing.png",dpi=180)
plt.close()

types = [k for k in ["International","Regional","National"] if k in entity_type]
pos = list(range(len(types)))
w = 0.25
plt.figure(figsize=(8.5,5))
plt.bar([p-w for p in pos],[entity_type[k]["entities"]/len(entities)*100 for k in types],width=w,label="Share of entities")
plt.bar(pos,[entity_type[k]["approved"]/approved_total*100 for k in types],width=w,label="Share of approved activities")
plt.bar([p+w for p in pos],[entity_type[k]["financing"]/entity_total*100 for k in types],width=w,label="Share of financing")
plt.xticks(pos,types)
plt.ylabel("Share (%)")
plt.title("GCF Delivery Structure by Entity Type")
plt.legend()
plt.tight_layout()
plt.savefig(OUT/"03_entity_type_structure.png",dpi=180)
plt.close()

plt.figure(figsize=(8.5,5))
plt.scatter(rp,fa,alpha=0.7)
mx,my = statistics.mean(rp),statistics.mean(fa)
den = sum((x-mx)**2 for x in rp)
slope = safe_div(sum((x-mx)*(y-my) for x,y in zip(rp,fa)),den)
intercept = my-slope*mx
xline = [min(rp),max(rp)]
plt.plot(xline,[intercept+slope*x for x in xline])
plt.xlabel("Number of Readiness Programme activities (# RP)")
plt.ylabel("Number of Funded Activities (# FA)")
plt.title(f"Readiness Engagement vs Funded Activities (Pearson r={pr:.2f})")
plt.grid(True,alpha=0.25)
plt.tight_layout()
plt.savefig(OUT/"05_readiness_vs_funded_activities.png",dpi=180)
plt.close()

year_stats = defaultdict(lambda: {"count":0,"financing":0.0})
for r in readiness:
    raw = str(r["Approved Date"]).strip()
    year = int(raw[:4]) if len(raw)>=4 and raw[:4].isdigit() else None
    if year:
        year_stats[year]["count"] += 1
        year_stats[year]["financing"] += num(r["Financing"])
years = sorted(year_stats)
avg = [safe_div(year_stats[y]["financing"],year_stats[y]["count"])/1e6 for y in years]
plt.figure(figsize=(8.5,5))
plt.plot(years,avg,marker="o")
plt.xlabel("Approval year")
plt.ylabel("Average readiness financing per activity (USD millions)")
plt.title("Average Readiness Grant Size Over Time")
plt.grid(True,alpha=0.25)
plt.tight_layout()
plt.savefig(OUT/"06_readiness_average_grant_trend.png",dpi=180)
plt.close()

print("\nCharts saved to outputs/.")
