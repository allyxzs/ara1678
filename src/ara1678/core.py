"""ara1678 — Hydrogen and Fuels Notebook: fuels energy density and emissions notebook.

Local-first, standard library only. Demo data is fictional and fixed
(reference date 2026-12-18) so output is deterministic offline.
value = Energy (MJ/kg); secondary = CO₂ (kg/kg fuel).
"""
PORT = 16780
DEMO = [
    {"name": "Hydrogen", "value": 120, "secondary": 0},
    {"name": "Methane", "value": 50, "secondary": 2.75},
    {"name": "Gasoline", "value": 44, "secondary": 3.16},
    {"name": "Diesel", "value": 43, "secondary": 3.18},
    {"name": "Ethanol", "value": 27, "secondary": 1.91},
    {"name": "Dry wood", "value": 16, "secondary": 1.6},
]

def analyze(items):
    """Summarize records: total, average, top record and its share."""
    s = {"agent": "ara1678", "count": len(items), "total": 0, "average": 0,
          "top": "", "top_value": 0, "top_share_pct": 0,
          "secondary_average": 0, "reference_date": "2026-12-18"}
    if not items:
        return s
    total = sum(i["value"] for i in items)
    top = max(items, key=lambda i: i["value"])
    s.update(total=round(total, 2), average=round(total / len(items), 2),
             secondary_average=round(sum(i["secondary"] for i in items) / len(items), 2),
             top=top["name"], top_value=top["value"],
             top_share_pct=round(top["value"] / total * 100, 1) if total else 0)
    return s

def helper(a, b):
    """Emissions intensity (g CO₂/MJ) (g/MJ), from Energy (MJ/kg) (a) and CO₂ (kg/kg fuel) (b)."""
    return b / a * 1000 if a else 0

def level(v):
    """Classify a helper result: low / moderate / high."""
    return "low" if v < 40 else "moderate" if v < 75 else "high"

def demo():
    return {"agent": "ara1678", "name": "Hydrogen and Fuels Notebook", "reference_date": "2026-12-18",
             "items": DEMO, "summary": analyze(DEMO)}

def grafico():
    """Deterministic SVG bar chart of the demo records."""
    mx = max(i["value"] for i in DEMO)
    bars = ""
    for idx, it in enumerate(DEMO):
        hgt = it["value"] / mx * 220
        x = 70 + idx * 105
        val = int(it["value"]) if float(it["value"]).is_integer() else it["value"]
        bars += (f'<rect x="{x}" y="{280-hgt:.1f}" width="62" height="{hgt:.1f}" rx="8" fill="#fb923c"/>'
                 f'<text x="{x+31}" y="302" fill="#dbe7ff" font-size="12" text-anchor="middle">{it["name"][:16]}</text>'
                 f'<text x="{x+31}" y="{268-hgt:.1f}" fill="#fff" font-size="14" text-anchor="middle">{val}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="340" viewBox="0 0 760 340">'
            '<rect width="760" height="340" fill="#070a12"/>'
            f'<text x="30" y="38" fill="#fff" font-size="24" font-family="sans-serif">ara1678 — Hydrogen and Fuels Notebook</text>'
            f'<text x="30" y="62" fill="#fb923c" font-size="15" font-family="sans-serif">Energy (MJ/kg)</text>'
            + bars + "</svg>\n")
