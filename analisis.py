"""Análisis: emisiones de CO2 en Perú vs. Latinoamérica (1990-último año).
Fuente: Our World in Data - CO2 data (CC BY 4.0), https://github.com/owid/co2-data"""
import json, urllib.request, os
import pandas as pd, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns

URL = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
RAW = "data/owid-co2-data.csv"
if not os.path.exists(RAW):
    urllib.request.urlretrieve(URL, RAW)
FUENTE = "Fuente: Our World in Data (OWID), CO2 data, CC BY 4.0"
LATAM = {"ARG":"Argentina","BOL":"Bolivia","BRA":"Brasil","CHL":"Chile","COL":"Colombia",
         "ECU":"Ecuador","PRY":"Paraguay","PER":"Perú","URY":"Uruguay","VEN":"Venezuela",
         "MEX":"México","CRI":"Costa Rica","PAN":"Panamá","GTM":"Guatemala","HND":"Honduras",
         "SLV":"El Salvador","NIC":"Nicaragua","DOM":"R. Dominicana","CUB":"Cuba"}
log = {}

# ---------- LIMPIEZA ----------
df = pd.read_csv(RAW)
log["registros_originales"] = len(df)
log["columnas_originales"] = df.shape[1]
log["duplicados"] = int(df.duplicated(["country","year"]).sum())
df = df.drop_duplicates(["country","year"])
n = len(df); df = df[df["iso_code"].notna() & ~df["iso_code"].astype(str).str.startswith("OWID")]
log["quitados_agregados_regiones"] = n - len(df)
n = len(df); df = df[df["iso_code"].isin(LATAM)]
log["quitados_fuera_de_latam"] = n - len(df)
n = len(df); df = df[df["year"] >= 1990]
log["quitados_antes_1990"] = n - len(df)
df["year"] = df["year"].astype(int)
df["pais"] = df["iso_code"].map(LATAM)
cols = ["pais","iso_code","year","population","gdp","co2","co2_per_capita","co2_per_gdp","coal_co2","oil_co2","gas_co2","cement_co2"]
df = df[cols]
log["faltantes_antes_co2_pc"] = int(df["co2_per_capita"].isna().sum())
log["faltantes_gdp"] = int(df["gdp"].isna().sum())
df = df.dropna(subset=["co2","co2_per_capita"])
ultimo = int(df["year"].max()); log["ultimo_anio"] = ultimo
# Solo países con serie completa 1990-último año
cuenta = df.groupby("pais")["year"].nunique()
completos = cuenta[cuenta == (ultimo-1990+1)].index
log["paises_excluidos_serie_incompleta"] = sorted(set(df["pais"]) - set(completos))
df = df[df["pais"].isin(completos)]
log["registros_finales"] = len(df); log["paises_finales"] = int(df["pais"].nunique())
df.to_csv("data/co2_latam_limpio.csv", index=False)

# ---------- ESTADÍSTICAS ----------
sns.set_theme(style="whitegrid")
desc = df.groupby("pais")["co2_per_capita"].describe().round(2)
desc.to_csv("results/estadisticas_descriptivas.csv")
a, b = df[df.year==1990].set_index("pais"), df[df.year==ultimo].set_index("pais")
cmp = pd.DataFrame({"pc_1990":a.co2_per_capita,"pc_ult":b.co2_per_capita,
                    "co2_1990":a.co2,"co2_ult":b.co2})
cmp["var_pc_%"] = ((cmp.pc_ult/cmp.pc_1990-1)*100).round(1)
cmp["var_total_%"] = ((cmp.co2_ult/cmp.co2_1990-1)*100).round(1)
cmp = cmp.sort_values("var_pc_%", ascending=False).round(2); cmp.to_csv("results/comparacion_1990_ultimo.csv")
rank_pc = cmp["pc_ult"].rank(ascending=False).astype(int)

# Desacople PIB-CO2 (Perú, base 1990=100)
p = df[df.pais=="Perú"].set_index("year").dropna(subset=["gdp"])
p = p[["gdp","co2","co2_per_capita"]]; idx = p/p.loc[p.index.min()]*100
ult_gdp = int(p.index.max())
corr = float(np.corrcoef(np.log(p.gdp), np.log(p.co2))[0,1])
# Mezcla por combustible Perú último año
pe = df[(df.pais=="Perú")&(df.year==ultimo)].iloc[0]
mix = pe[["coal_co2","oil_co2","gas_co2","cement_co2"]].astype(float); mix_pct = (mix/mix.sum()*100).round(1)

res = {"log":log,"peru":{"pc_1990":cmp.loc["Perú","pc_1990"],"pc_ult":cmp.loc["Perú","pc_ult"],
   "var_pc":cmp.loc["Perú","var_pc_%"],"co2_1990":cmp.loc["Perú","co2_1990"],"co2_ult":cmp.loc["Perú","co2_ult"],
   "var_total":cmp.loc["Perú","var_total_%"],"rank_pc_ult":int(rank_pc["Perú"]),"n":len(cmp),
   "mediana_latam_pc_ult":round(float(cmp.pc_ult.median()),2),"corr_log_pib_co2":round(corr,3),
   "gdp_idx_final":round(float(idx.gdp.iloc[-1]),0),"co2_idx_final":round(float(idx.co2.iloc[-1]),0),
   "anio_gdp_final":ult_gdp,"mezcla_%":mix_pct.to_dict()},
   "mayor_var_pc":cmp.index[0],"menor_var_pc":cmp.index[-1]}
json.dump(res, open("results/resumen.json","w"), ensure_ascii=False, indent=2, default=float)

# ---------- GRÁFICOS ----------
fig, ax = plt.subplots(figsize=(9,5))
for pais in df.pais.unique():
    d = df[df.pais==pais]
    if pais=="Perú": ax.plot(d.year,d.co2_per_capita,lw=3.2,color="#d62728",label="Perú",zorder=5)
    else: ax.plot(d.year,d.co2_per_capita,lw=1,color="grey",alpha=.55)
ax.plot([],[],color="grey",label="Otros países de Latinoamérica")
ax.set_title("CO₂ per cápita: Perú vs. Latinoamérica, 1990–%d"%ultimo); ax.set_xlabel("Año"); ax.set_ylabel("Toneladas de CO₂ por persona")
ax.legend(); fig.text(0.01,0.01,FUENTE,fontsize=7,color="gray"); fig.tight_layout(rect=(0,.03,1,1)); fig.savefig("results/g1_serie_per_capita.png",dpi=130); plt.close()

fig, ax = plt.subplots(figsize=(9,6)); c = cmp.sort_values("var_pc_%")
cols_b = ["#d62728" if i=="Perú" else "#4c78a8" for i in c.index]
ax.barh(c.index,c["var_pc_%"],color=cols_b); ax.axvline(0,color="k",lw=.8)
ax.set_title("Cambio del CO₂ per cápita entre 1990 y %d (%%)"%ultimo); ax.set_xlabel("Variación porcentual"); ax.set_ylabel("País")
fig.text(0.01,0.01,FUENTE,fontsize=7,color="gray"); fig.tight_layout(rect=(0,.03,1,1)); fig.savefig("results/g2_variacion_por_pais.png",dpi=130); plt.close()

fig, ax = plt.subplots(figsize=(9,5))
ax.plot(idx.index,idx.gdp,lw=2.5,label="PIB (constante)",color="#2ca02c"); ax.plot(idx.index,idx.co2,lw=2.5,label="CO₂ total",color="#d62728")
ax.plot(idx.index,idx.co2_per_capita,lw=2,ls="--",label="CO₂ per cápita",color="#ff7f0e"); ax.axhline(100,color="k",lw=.6)
ax.set_title("Perú: PIB vs. emisiones de CO₂ (1990 = 100)"); ax.set_xlabel("Año"); ax.set_ylabel("Índice (1990 = 100)"); ax.legend()
fig.text(0.01,0.01,FUENTE,fontsize=7,color="gray"); fig.tight_layout(rect=(0,.03,1,1)); fig.savefig("results/g3_peru_pib_vs_co2.png",dpi=130); plt.close()

fig, ax = plt.subplots(figsize=(6,6)); mp = mix_pct[mix_pct>0].astype(float)
ax.pie(mp,labels=["Petróleo" if k=="oil_co2" else "Gas" if k=="gas_co2" else "Carbón" if k=="coal_co2" else "Cemento" for k in mp.index],autopct="%1.1f%%",startangle=90,colors=sns.color_palette("Set2"))
ax.set_title("Perú: origen del CO₂ por fuente, %d"%ultimo); fig.text(0.01,0.01,FUENTE,fontsize=7,color="gray"); fig.tight_layout(rect=(0,.04,1,1)); fig.savefig("results/g4_peru_fuentes.png",dpi=130); plt.close()
print(json.dumps(res,ensure_ascii=False,indent=1,default=float)); print(cmp)
