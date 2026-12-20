# CO₂ en Perú vs. Latinoamérica (1990–2025)
Proyecto final – Fundamentos de Ciencia de Datos (ISIL, 2026-20).

**Pregunta:** ¿Perú ha logrado desacoplar su crecimiento económico de sus emisiones de CO₂ frente a otros países de Latinoamérica?

## Estructura
- `data/owid-co2-data.csv`: datos originales (OWID, CC BY 4.0). `data/co2_latam_limpio.csv`: datos limpios.
- `code/analisis.py`: descarga, limpieza, estadísticas y gráficos. `code/build_page.py`: genera `docs/index.html`. `code/build_report.py`: informe PDF.
- `results/`: gráficos, estadísticas y `resumen.json`. `docs/`: página publicada (GitHub Pages, carpeta `/docs`).

## Ejecutar
```
pip install -r requirements.txt
python code/analisis.py && python code/build_page.py
```
Fuente: Our World in Data, https://github.com/owid/co2-data
