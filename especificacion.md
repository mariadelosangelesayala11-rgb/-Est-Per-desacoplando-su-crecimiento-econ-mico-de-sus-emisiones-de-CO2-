# Especificación: CO₂ en Perú vs. Latinoamérica

## Propósito y usuarios
Responder con datos si Perú ha desacoplado su crecimiento económico de sus emisiones de CO₂. Usuarios: equipos de política ambiental y planificación energética.

## Alcance inicial
19 países de Latinoamérica con serie completa, 1990–2025 (PIB hasta 2022). Solo CO₂ territorial.
**Para después:** incluir deforestación (CO₂ por cambio de uso de suelo), otros gases, emisiones por consumo, proyecciones.

## Flujo principal
Entrada: CSV de OWID (`owid-co2-data.csv`) → Proceso: limpieza y cálculos con pandas → Salida: 4 gráficos, tablas, `resumen.json`, página `docs/index.html`.

## Reglas
- Excluir agregados (códigos ISO que empiezan con `OWID`), países fuera de Latinoamérica y años < 1990.
- Conservar solo países con serie completa.
- Todas las cifras de la página se generan desde `results/resumen.json`.

## Supuestos
- El PIB (`gdp`) llega hasta 2022; la comparación PIB–CO₂ se limita a ese año.
- Licencia CC BY 4.0: citar a Our World in Data.

## Criterios de aceptación
| Caso | Entrada o acción | Resultado esperado | Estado |
|---|---|---|---|
| Uso normal | Ejecutar `python code/analisis.py` | 684 registros finales (19 países × 36 años) | Verificado |
| Uso normal | CO₂ per cápita de Perú 1990 y 2025 | 0.974 y 1.995 t (coincide con el CSV original) | Verificado |
| Límite | PIB después de 2022 | Sin datos: no se usa en el índice | Verificado |
| Entrada inválida | Duplicados país–año | 0 duplicados encontrados | Verificado |
| Publicación | Abrir la URL de GitHub Pages | Muestra 4 gráficos y la tabla | Pendiente |
