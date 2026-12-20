import json
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Spacer, PageBreak, Image, Table, TableStyle
from reportlab.lib import colors
r = json.load(open("results/resumen.json")); p, L = r["peru"], r["log"]; A = L["ultimo_anio"]
from reportlab.platypus import Paragraph as _P
def Paragraph(t, st): return _P(t.replace('₂','<sub>2</sub>'), st)
S = getSampleStyleSheet()
B = ParagraphStyle("B", parent=S["Normal"], fontSize=10.5, leading=15, alignment=TA_JUSTIFY, spaceAfter=6)
H = ParagraphStyle("H", parent=S["Heading1"], fontSize=14, textColor=colors.HexColor("#1a5fa8"), spaceBefore=8)
C = ParagraphStyle("C", parent=B, alignment=TA_CENTER, fontSize=9, textColor=colors.grey)
T = ParagraphStyle("T", parent=S["Title"], fontSize=20, leading=26)
CP = ParagraphStyle("CP", parent=B, alignment=TA_CENTER, fontSize=12, leading=20)
def img(f, w=14.5): 
    from PIL import Image as I; iw, ih = I.open(f).size; return Image(f, width=w*cm, height=w*cm*ih/iw)
s = []
# Carátula
s += [Spacer(1,3*cm), Paragraph("TRABAJO FINAL", CP), Paragraph("FUNDAMENTOS DE CIENCIA DE DATOS", CP), Spacer(1,1*cm),
 Paragraph("¿Está Perú desacoplando su crecimiento económico de sus emisiones de CO₂?<br/>Comparación con Latinoamérica, 1990–%d" % A, T), Spacer(1,2*cm),
 Paragraph("<b>Curso:</b> Fundamentos de Ciencia de Datos<br/><b>NRC:</b> [completar]<br/><b>Docente:</b> [completar]<br/><b>Estudiante:</b> [completar]<br/><b>Periodo:</b> 2026-20", CP), PageBreak()]
# 1
s += [Paragraph("1. Pregunta, datos y alcance", H),
 Paragraph("<b>Pregunta principal.</b> ¿Ha logrado Perú que sus emisiones de CO₂ crezcan más lentamente que su economía, en comparación con otros países de Latinoamérica? Preguntas de análisis: (a) ¿cómo evolucionó el CO₂ per cápita peruano frente a la región?; (b) ¿qué países aumentaron más sus emisiones?; (c) ¿crece el CO₂ al ritmo del PIB?; (d) ¿qué combustibles explican las emisiones?", B),
 Paragraph("<b>Para quién y qué decisión.</b> El resultado está pensado para equipos de política ambiental y planificación energética (por ejemplo, un ministerio o una consultora). Ayuda a decidir en qué fuentes de emisión priorizar acciones de mitigación sin frenar el crecimiento.", B),
 Paragraph("<b>Fuente y obtención.</b> Se usó el conjunto <i>CO2 and Greenhouse Gas Emissions</i> de Our World in Data (OWID), publicado en GitHub (https://github.com/owid/co2-data). El script <font face='Courier'>code/analisis.py</font> lo descarga automáticamente del archivo CSV. No hubo web scraping ni datos personales: son estadísticas nacionales por país y año.", B),
 Paragraph("<b>Permiso de uso.</b> OWID publica estos datos bajo licencia Creative Commons BY 4.0, que permite usarlos y compartirlos citando la fuente. La fuente se cita en la página y en este informe.", B),
 Paragraph("<b>Variables principales.</b> <i>country/iso_code</i> (país), <i>year</i> (año), <i>co2</i> (millones de toneladas), <i>co2_per_capita</i> (toneladas por persona), <i>gdp</i> (PIB en dólares internacionales constantes), <i>population</i>, y emisiones por fuente: <i>oil_co2, gas_co2, coal_co2, cement_co2</i>.", B),
 Paragraph("<b>Alcance.</b> 19 países de Latinoamérica con datos completos entre 1990 y %d. Se miden emisiones territoriales de CO₂ (no incluyen deforestación ni otros gases)." % A, B)]
# 2
t = Table([["Paso de limpieza","Registros"],["Original (todos los países y regiones)",f"{L['registros_originales']:,}"],
 ["Duplicados país-año eliminados",str(L['duplicados'])],["Agregados regionales eliminados (mundo, continentes, etc.)",f"{L['quitados_agregados_regiones']:,}"],
 ["Países fuera de Latinoamérica eliminados",f"{L['quitados_fuera_de_latam']:,}"],["Años anteriores a 1990 eliminados",f"{L['quitados_antes_1990']:,}"],
 ["Registros finales (19 países × 36 años)",str(L['registros_finales'])]],colWidths=[11.5*cm,3.5*cm])
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#1a5fa8")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.4,colors.grey),("FONTSIZE",(0,0),(-1,-1),9),("ALIGN",(1,0),(1,-1),"RIGHT"),("FONTNAME",(0,-1),(-1,-1),"Helvetica-Bold")]))
s += [PageBreak(), Paragraph("2. Procesamiento y análisis", H),
 Paragraph("<b>Herramientas.</b> Python 3 con pandas (limpieza y cálculos), matplotlib y seaborn (gráficos) y un script que genera la página HTML a partir de los resultados. Se usó Claude (asistente de IA) para escribir y depurar el código. Se usó la skill <i>inicia-tu-proyecto-datos</i> para armar los archivos de contexto <i>especificacion.md, AGENTS.md, CLAUDE.md y memory.md</i> (en la raíz del repositorio), que guiaron al asistente de programación. No se usaron MCP. Todo el código está en el repositorio.", B),
 Paragraph("<b>Limpieza.</b> Se revisaron tipos (el año se convirtió a entero), duplicados (0), formatos de nombres (se tradujeron a español) y valores faltantes. En las columnas usadas, <i>co2</i> y <i>co2_per_capita</i> no tenían faltantes; <i>gdp</i> tuvo %d faltantes, concentrados en los años recientes (el PIB solo llega a 2022), por lo que el análisis PIB-CO₂ se limita a 1990–2022. Ningún país se excluyó por serie incompleta." % L['faltantes_gdp'], B), t, Spacer(1,8),
 Paragraph("<b>Cálculos.</b> Estadísticas descriptivas del CO₂ per cápita por país (media, desvío, mínimo, máximo; <i>results/estadisticas_descriptivas.csv</i>); variación porcentual 1990–%d de CO₂ per cápita y total; ranking regional; índice base 1990=100 de PIB y CO₂ en Perú; correlación entre los logaritmos del PIB y del CO₂; y participación de cada combustible en %d." % (A,A), B),
 Paragraph("<b>Visualización 1 – Evolución del CO₂ per cápita.</b>", B), img("results/g1_serie_per_capita.png", 12.5),
 Paragraph("<b>Interpretación.</b> Perú (rojo) partió de %.2f t por persona en 1990 y llegó a %.2f t en %d: se duplicó (+%.0f%%), pero sigue por debajo de la mediana regional (%.2f t) y muy lejos de países como Chile o Argentina." % (p['pc_1990'],p['pc_ult'],A,p['var_pc'],p['mediana_latam_pc_ult']), B),
 Paragraph("<b>Visualización 2 – Cambio por país.</b>", B), img("results/g2_variacion_por_pais.png", 11.5),
 Paragraph("<b>Interpretación.</b> Casi toda la región aumentó sus emisiones por habitante; solo México, Cuba y Venezuela las redujeron, en el caso venezolano por la caída de su economía. Perú (+%.0f%%) está en la mitad superior de crecimiento, aunque parte de un nivel bajo. El mayor aumento fue el de %s." % (p['var_pc'], r['mayor_var_pc']), B),
 Paragraph("<b>Visualización 3 – PIB vs. CO₂ en Perú.</b>", B), img("results/g3_peru_pib_vs_co2.png", 12.5),
 Paragraph("<b>Interpretación.</b> Con base 1990=100, el PIB llegó a %.0f en %d y el CO₂ total a %.0f. Es decir, el CO₂ creció algo menos que la economía (desacople relativo), pero no disminuyó (no hay desacople absoluto). La correlación entre logaritmos es %.2f." % (p['gdp_idx_final'],p['anio_gdp_final'],p['co2_idx_final'],p['corr_log_pib_co2']), B),
 Paragraph("<b>Visualización 4 – Fuentes de emisión.</b>", B), img("results/g4_peru_fuentes.png", 7.5),
 Paragraph("<b>Interpretación.</b> En %d el %.1f%% del CO₂ peruano provino del petróleo y el %.1f%% del gas natural; el carbón es marginal (%.1f%%)." % (A,p['mezcla_%']['oil_co2'],p['mezcla_%']['gas_co2'],p['mezcla_%']['coal_co2']), B)]
# 3
s += [Paragraph("3. Hallazgos y limitaciones", H),
 Paragraph("<b>Hallazgo 1.</b> Las emisiones totales de Perú aumentaron %.0f%% desde 1990 (de %.1f a %.1f millones de toneladas) y las per cápita se duplicaron (+%.0f%%): el país no ha reducido su huella de carbono." % (p['var_total'],p['co2_1990'],p['co2_ult'],p['var_pc']), B),
 Paragraph("<b>Hallazgo 2.</b> Perú emite menos por habitante que la mediana latinoamericana (%.2f vs. %.2f t; puesto %d de %d), y su crecimiento fue similar al de la región: no es un caso extremo, ni positivo ni negativo." % (p['pc_ult'],p['mediana_latam_pc_ult'],p['rank_pc_ult'],p['n']), B),
 Paragraph("<b>Hallazgo 3.</b> Hay un desacople relativo leve con el PIB, pero no absoluto. Como cerca del %.0f%% proviene del petróleo, la política con más impacto estaría en el transporte y los combustibles líquidos." % p['mezcla_%']['oil_co2'], B),
 Paragraph("<b>Respuesta a la pregunta.</b> No: Perú ha moderado el ritmo de sus emisiones respecto de su economía, pero no las ha desacoplado en términos absolutos.", B),
 Paragraph("<b>Limitaciones.</b> (1) Solo se miden emisiones territoriales de CO₂; no incluyen deforestación, que en Perú es relevante, ni otros gases. (2) El PIB llega hasta 2022, por lo que la comparación con el CO₂ es parcial. (3) Los datos son estimaciones de OWID a partir de fuentes como el Global Carbon Project; pueden revisarse. (4) La correlación no implica causalidad y no se controlaron otros factores (clima, población, estructura productiva).", B),
 Paragraph("<b>Consideración ética.</b> Las cifras por país pueden usarse para señalar responsabilidades sin contexto: un país pequeño puede tener emisiones per cápita altas, y uno grande, bajas. Por eso se muestran valores totales y per cápita, se cita la fuente y se evita atribuir causas que los datos no prueban. No se usaron datos personales.", B)]
# 4
s += [Paragraph("4. Aprendizaje del curso y aporte de la IA", H),
 Paragraph("<b>Aporte del curso.</b> El curso permitió plantear una pregunta respondible con datos, y aplicar el flujo completo: obtención, limpieza (tipos, faltantes, duplicados, formatos), estadística descriptiva, elección de gráficos según la pregunta y comunicación de resultados. Conceptos como la diferencia entre valores totales y per cápita, o el uso de un índice base para comparar series de distinta escala, vinieron de lo aprendido en clase.", B),
 Paragraph("<b>Aporte específico de la IA.</b> Claude propuso la estructura del proyecto, escribió el script de limpieza y análisis en pandas y generó los gráficos y la página. Un punto concreto: la IA sugirió filtrar los códigos ISO que empiezan con «OWID», que son regiones agregadas (mundo, continentes) y que habrían duplicado el conteo.", B),
 Paragraph("<b>Qué se aceptó o modificó.</b> Se aceptó el filtro de agregados y el índice base 1990=100. Se modificó el alcance: el análisis se limitó a 1990–2022 para el PIB, porque ese indicador no tiene datos posteriores, y se descartó una comparación de «desacople» que ignoraba ese límite. [Ajustar esta sección con tus propias decisiones reales.]", B),
 Paragraph("<b>Cómo se comprobó.</b> Se recalcularon valores directamente del CSV original: para Perú, el CO₂ per cápita fue 0.974 t en 1990 y 1.995 t en 2025, y el total 21.43 y 69.00 millones de toneladas, coincidentes con los resultados del script. También se verificó que el número de registros finales (684) es igual a 19 países × 36 años.", B)]
# 5
s += [Paragraph("5. Enlaces del proyecto", H),
 Paragraph("<b>Repositorio de GitHub:</b> [pegar enlace del repositorio]<br/><b>Página publicada:</b> [pegar enlace de GitHub Pages]<br/><b>Video (anexo):</b> [pegar enlace del video]", B),
 Paragraph("<b>Referencia (APA).</b> Ritchie, H., Rosado, P., &amp; Roser, M. (2023). <i>CO₂ and greenhouse gas emissions</i>. Our World in Data. https://github.com/owid/co2-data", B)]
def foot(c, d): c.setFont("Helvetica",8); c.setFillColor(colors.grey); c.drawString(2*cm,1.2*cm,"Fuente de datos: Our World in Data (CC BY 4.0)"); c.drawRightString(19*cm,1.2*cm,str(d.page))
SimpleDocTemplate("results/Informe_Trabajo_Final.pdf", pagesize=A4, leftMargin=2*cm, rightMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm).build(s, onLaterPages=foot)
