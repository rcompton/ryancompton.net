"""Draw trucks_vs_construction.svg: percent change since 1975 in average new
U.S. vehicle weight (especially pickup trucks) vs. U.S. construction labor
productivity, 1975-2025.

    python3 plot.py
"""

import csv
from pathlib import Path

ROOT = Path(__file__).parent
FONT = "-apple-system, BlinkMacSystemFont, 'Helvetica Neue', Helvetica, Arial, sans-serif"

W, H = 840, 536
L, R, T, B = 68, 242, 108, 86
X0, X1 = 1975, 2025
Y0, Y1 = -45.0, 48.0


def sx(year):
    return L + (W - L - R) * (year - X0) / (X1 - X0)


def sy(val):
    return T + (H - T - B) * (1 - (val - Y0) / (Y1 - Y0))


def pts(rows, key):
    return " ".join(f"{sx(r['year']):.1f},{sy(r[key] - 100.0):.1f}" for r in rows)


def main():
    rows = []
    with (ROOT / "data.csv").open() as f:
        for r in csv.DictReader(f):
            rows.append({
                "year": int(r["year"]),
                "pickup_lbs": int(r["pickup_lbs"]),
                "all_lbs": int(r["all_vehicles_lbs"]),
                "pickup": float(r["pickup_idx75"]),
                "all": float(r["all_vehicles_idx75"]),
                "con": float(r["construction_prod_idx75"]),
                "con_usd": int(r["construction_va_per_fte_2017usd"]),
            })

    rows_final = [r for r in rows if r["year"] <= 2024]
    rows_prelim = [r for r in rows if r["year"] >= 2024]
    first, last = rows[0], rows[-1]
    peak_pickup = max(rows, key=lambda r: r["pickup"])
    low_all = min(rows, key=lambda r: r["all"])

    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'font-family="{FONT}">',
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{L}" y="32" fill="#111827" font-size="19" font-weight="700" letter-spacing="-0.3">'
        'Since 1975, pick-up trucks have grown 34% in weight</text>',
        f'<text x="{L}" y="55" fill="#111827" font-size="19" font-weight="700" letter-spacing="-0.3">'
        'while US construction productivity has declined 36%</text>',
        f'<text x="{L}" y="77" fill="#4b5563" font-size="12.5">'
        'Percent change since 1975 · Average new U.S. vehicle weight vs. construction value added per worker</text>',
    ]

    # Subtle shaded divergence band between pickup weight and construction productivity (1987-2025)
    band_rows = [r for r in rows if r["year"] >= 1987]
    upper = " ".join(f"{sx(r['year']):.1f},{sy(r['pickup'] - 100.0):.1f}" for r in band_rows)
    lower = " ".join(f"{sx(r['year']):.1f},{sy(r['con'] - 100.0):.1f}" for r in reversed(band_rows))
    s.append(f'<polygon points="{upper} {lower}" fill="#f1f5f9" opacity="0.6"/>')

    # Horizontal gridlines & y-axis labels
    for v in (-40, -20, 0, 20, 40):
        y = sy(v)
        lbl = "0%" if v == 0 else (f"+{v}%" if v > 0 else f"−{abs(v)}%")
        if v == 0:
            s.append(f'<line x1="{L}" y1="{y:.1f}" x2="{W - R}" y2="{y:.1f}" '
                     'stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4,3"/>')
            s.append(f'<text x="{L - 10}" y="{y + 4:.1f}" text-anchor="end" '
                     f'fill="#374151" font-size="12" font-weight="600">{lbl}</text>')
        else:
            s.append(f'<line x1="{L}" y1="{y:.1f}" x2="{W - R}" y2="{y:.1f}" '
                     'stroke="#e5e7eb" stroke-width="1"/>')
            s.append(f'<text x="{L - 10}" y="{y + 4:.1f}" text-anchor="end" '
                     f'fill="#6b7280" font-size="12">{lbl}</text>')

    # X-axis baseline & ticks
    y_bot = H - B
    s.append(f'<line x1="{L}" y1="{y_bot}" x2="{W - R}" y2="{y_bot}" stroke="#d1d5db" stroke-width="1"/>')
    for yr in range(1975, 2026, 5):
        x = sx(yr)
        major = (yr % 10 == 5)
        tick_h = 6 if major else 3.5
        s.append(f'<line x1="{x:.1f}" y1="{y_bot}" x2="{x:.1f}" y2="{y_bot + tick_h}" '
                 f'stroke="{"#9ca3af" if major else "#d1d5db"}" stroke-width="1"/>')
        if major:
            s.append(f'<text x="{x:.1f}" y="{y_bot + 20}" text-anchor="middle" '
                     f'fill="#6b7280" font-size="12">{yr}</text>')

    s.append(f'<text transform="translate(18,{(T + H - B) / 2:.1f}) rotate(-90)" '
             'text-anchor="middle" fill="#6b7280" font-size="11.5">Change since 1975</text>')

    # Series lines
    s.append(f'<polyline fill="none" stroke="#64748b" stroke-width="1.9" stroke-linejoin="round" '
             f'stroke-linecap="round" points="{pts(rows_final, "all")}"/>')
    s.append(f'<polyline fill="none" stroke="#64748b" stroke-width="1.9" stroke-dasharray="3,2.5" '
             f'stroke-linecap="round" points="{pts(rows_prelim, "all")}"/>')

    s.append(f'<polyline fill="none" stroke="#2563eb" stroke-width="2.8" stroke-linejoin="round" '
             f'stroke-linecap="round" points="{pts(rows_final, "pickup")}"/>')
    s.append(f'<polyline fill="none" stroke="#2563eb" stroke-width="2.8" stroke-dasharray="3,2.5" '
             f'stroke-linecap="round" points="{pts(rows_prelim, "pickup")}"/>')

    s.append(f'<polyline fill="none" stroke="#b91c1c" stroke-width="2.8" stroke-linejoin="round" '
             f'stroke-linecap="round" points="{pts(rows, "con")}"/>')

    # Origin & endpoint dots
    s.append(f'<circle cx="{sx(1975):.1f}" cy="{sy(0):.1f}" r="3.5" fill="#ffffff" '
             'stroke="#374151" stroke-width="1.6"/>')
    s.append(f'<circle cx="{sx(2025):.1f}" cy="{sy(last["pickup"] - 100.0):.1f}" r="4" '
             'fill="#ffffff" stroke="#2563eb" stroke-width="2.2"/>')
    s.append(f'<circle cx="{sx(2025):.1f}" cy="{sy(last["all"] - 100.0):.1f}" r="3.5" '
             'fill="#ffffff" stroke="#64748b" stroke-width="1.8"/>')
    s.append(f'<circle cx="{sx(2025):.1f}" cy="{sy(last["con"] - 100.0):.1f}" r="4" fill="#b91c1c"/>')

    # Inline callouts
    px, py = sx(peak_pickup["year"]), sy(peak_pickup["pickup"] - 100.0)
    s.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.2" fill="#2563eb"/>')
    s.append(f'<line x1="{px:.1f}" y1="{py - 4:.1f}" x2="{px:.1f}" y2="{sy(42.2):.1f}" '
             'stroke="#93c5fd" stroke-width="1"/>')
    s.append(f'<text x="{px:.1f}" y="{sy(43.8):.1f}" text-anchor="middle" '
             'fill="#1d4ed8" font-size="11" font-weight="500">'
             f'Peak: {peak_pickup["pickup_lbs"]:,} lbs ({peak_pickup["year"]})</text>')

    lx, ly = sx(low_all["year"]), sy(low_all["all"] - 100.0)
    s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="2.6" fill="#64748b"/>')
    s.append(f'<text x="{lx + 6:.1f}" y="{ly + 15:.1f}" text-anchor="start" '
             'fill="#64748b" font-size="10.5">'
             f'1981 low: {low_all["all_lbs"]:,} lbs</text>')

    # Direct right-hand end labels
    rx = W - R + 14
    yp = sy(last["pickup"] - 100.0)
    s.append(f'<text x="{rx}" y="{yp - 2:.1f}" fill="#1d4ed8" font-size="13.5" font-weight="700">'
             'Pickup trucks  +34%</text>')
    s.append(f'<text x="{rx}" y="{yp + 14:.1f}" fill="#6b7280" font-size="11.5">'
             f'{first["pickup_lbs"]:,} → {last["pickup_lbs"]:,} lbs (EPA)</text>')

    ya = sy(last["all"] - 100.0)
    s.append(f'<text x="{rx}" y="{ya - 2:.1f}" fill="#475569" font-size="13" font-weight="600">'
             'All new vehicles  +9%</text>')
    s.append(f'<text x="{rx}" y="{ya + 14:.1f}" fill="#6b7280" font-size="11.5">'
             f'{first["all_lbs"]:,} → {last["all_lbs"]:,} lbs (+39% vs. \'81)</text>')

    yc = sy(last["con"] - 100.0)
    s.append(f'<text x="{rx}" y="{yc - 2:.1f}" fill="#b91c1c" font-size="13.5" font-weight="700">'
             'Construction productivity  −36%</text>')
    s.append(f'<text x="{rx}" y="{yc + 14:.1f}" fill="#6b7280" font-size="11.5">'
             f'${round(first["con_usd"] / 1000)}k → ${round(last["con_usd"] / 1000)}k / FTE (2017 $, BEA)</text>')

    # Footer
    s.append(f'<text x="{L}" y="{H - 29}" fill="#6b7280" font-size="10.5">'
             'Sources: EPA Automotive Trends Report (Feb 2026; MY 2025 prelim., open circles); '
             'BEA GDP by Industry &amp; NIPA Table 6.5 (Dec 2026),</text>')
    s.append(f'<text x="{L}" y="{H - 15}" fill="#6b7280" font-size="10.5">'
             'following Goolsbee &amp; Syverson (BFI, 2023). EPA weights are inertia weight '
             '(curb + 300 lbs). Overall U.S. productivity rose +103%.</text>')
    s.append("</svg>")

    out = ROOT / "trucks_vs_construction.svg"
    out.write_text("\n".join(s) + "\n")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
