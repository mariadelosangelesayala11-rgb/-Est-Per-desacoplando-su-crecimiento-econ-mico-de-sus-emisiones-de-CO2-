import json, shutil, pandas as pd, html
r = json.load(open("results/resumen.json")); p, L = r["peru"], r["log"]
cmp = pd.read_csv("results/comparacion_1990_ultimo.csv")
for g in ["g1_serie_per_capita","g2_variacion_por_pais","g3_peru_pib_vs_co2","g4_peru_fuentes"]:
    shutil.copy(f"results/{g}.png", f"docs/{g}.png")
rows = "".join(f"<tr class='{'pe' if x.pais=='Perú' else ''}'><td>{x.pais}</td><td>{x.pc_1990:.2f}</td><td>{x.pc_ult:.2f}</td><td>{x.varpc:+.1f}%</td></tr>" for x in cmp.rename(columns={'var_pc_%':'varpc'}).itertuples())
A = L["ultimo_anio"]
page = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>CO₂ en Perú vs. Latinoamérica</title><style>
body{{font-family:system-ui,sans-serif;max-width:860px;margin:auto;padding:1rem;line-height:1.6;color:#222}}
h1{{color:#b3261e}} img{{max-width:100%}} .k{{display:flex;gap:1rem;flex-wrap:wrap}} .k div{{flex:1;min-width:180px;background:#f4f4f4;padding:1rem;border-radius:8px}}
.k b{{font-size:1.8rem;display:block}} table{{border-collapse:collapse;width:100%}} td,th{{border-bottom:1px solid #ddd;padding:4px 8px;text-align:right}} td:first-child,th:first-child{{text-align:left}} .pe{{background:#fde8e6;font-weight:bold}}
footer{{font-size:.85rem;color:#666;margin-top:2rem}}</style></head><body>
<h1>¿Está Perú desacoplando su crecimiento de sus emisiones de CO₂?</h1>
<p><b>Para quién:</b> equipos de política ambiental y planificación energética. <b>Decisión:</b> priorizar dónde actuar para reducir emisiones sin frenar el crecimiento.</p>
<div class="k"><div><b>{p['pc_1990']:.2f} → {p['pc_ult']:.2f} t</b>CO₂ per cápita de Perú, 1990 → {A}</div>
<div><b>{p['var_total']:+.0f}%</b>emisiones totales de Perú desde 1990</div>
<div><b>{p['rank_pc_ult']}.º de {p['n']}</b>puesto en CO₂ per cápita en Latinoamérica ({A}); mediana regional: {p['mediana_latam_pc_ult']} t</div></div>
<h2>1. ¿Cómo evolucionó Perú frente a la región?</h2><img src="g1_serie_per_capita.png" alt="Serie CO2 per capita">
<p>Las emisiones per cápita de Perú pasaron de {p['pc_1990']:.2f} a {p['pc_ult']:.2f} t (+{p['var_pc']:.0f}%) y hoy están ligeramente por debajo de la mediana regional.</p>
<h2>2. ¿Qué países crecieron más?</h2><img src="g2_variacion_por_pais.png" alt="Variación por país">
<p>Perú está en el grupo medio-alto de crecimiento. {r['mayor_var_pc']} tuvo el mayor aumento y {r['menor_var_pc']} la mayor reducción (asociada a su contracción económica).</p>
<h2>3. ¿Crece el CO₂ al ritmo del PIB?</h2><img src="g3_peru_pib_vs_co2.png" alt="PIB vs CO2">
<p>Hasta {p['anio_gdp_final']} (último año con PIB), el PIB se multiplicó a {p['gdp_idx_final']:.0f} (base 1990=100) y el CO₂ a {p['co2_idx_final']:.0f}. La correlación entre logaritmos es {p['corr_log_pib_co2']}: hay un desacople relativo leve, no absoluto.</p>
<h2>4. ¿De dónde viene el CO₂ peruano?</h2><img src="g4_peru_fuentes.png" alt="Fuentes" style="max-width:420px">
<p>Petróleo {p['mezcla_%']['oil_co2']}%, gas {p['mezcla_%']['gas_co2']}%, cemento {p['mezcla_%']['cement_co2']}% y carbón {p['mezcla_%']['coal_co2']}%: el transporte y los combustibles líquidos son la prioridad.</p>
<h2>Tabla comparativa (t CO₂ per cápita)</h2><table><tr><th>País</th><th>1990</th><th>{A}</th><th>Cambio</th></tr>{rows}</table>
<h2>Datos y limpieza</h2><p>{L['registros_originales']:,} registros originales → {L['registros_finales']} finales ({L['paises_finales']} países, 1990–{A}). Se eliminaron agregados regionales, países fuera de Latinoamérica y años previos a 1990; duplicados: {L['duplicados']}.</p>
<footer>Fuente: Our World in Data (OWID), CO₂ data, licencia CC BY 4.0 — <a href="https://github.com/owid/co2-data">github.com/owid/co2-data</a>. Gráficos y cifras generados por <code>code/analisis.py</code>. Emisiones territoriales (no incluyen cambio de uso de suelo).</footer></body></html>"""
open("docs/index.html","w",encoding="utf-8").write(page)
