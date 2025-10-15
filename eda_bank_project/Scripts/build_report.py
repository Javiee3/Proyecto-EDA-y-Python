from config import DATA_PRO
from common import df_to_md, month_key
import pandas as pd
import numpy as np

def build_report():
    df = pd.read_csv(DATA_PRO / "bank_customers_merged.csv")

    n_rows, n_cols = len(df), df.shape[1]
    conv_rate = df["y_bool"].mean()*100 if "y_bool" in df.columns else np.nan

    nulls_tbl = (
        df.isna().mean().sort_values(ascending=False)
          .head(15).mul(100).round(2).reset_index()
    )
    nulls_tbl.columns = ["columna","% nulos"]

    top_jobs_count = df["job"].value_counts().head(10).reset_index() if "job" in df.columns else None
    if top_jobs_count is not None:
        top_jobs_count.columns = ["job","conteo"]

    top_jobs_rate = None
    if {"job","y_bool"}.issubset(df.columns):
        top_jobs_rate = (
            df.groupby("job", observed=False)["y_bool"].mean()
              .sort_values(ascending=True if df["y_bool"].mean() is np.nan else False)
              .sort_values(ascending=False).head(10)
              .mul(100).round(2).reset_index()
        )
        top_jobs_rate.columns = ["job","tasa_%"]

    conv_by_duration = None
    if {"duration","y_bool"}.issubset(df.columns):
        try:
            bins = pd.qcut(df["duration"], q=10, duplicates="drop")
            conv_by_duration = (
                df.groupby(bins, observed=False)["y_bool"].mean()
                  .mul(100).round(2).reset_index()
            )
            conv_by_duration.columns = ["decil_duracion","tasa_%"]
        except Exception:
            pass

    conv_by_campaign = None
    if {"campaign","y_bool"}.issubset(df.columns):
        buckets = pd.cut(df["campaign"], bins=[0,1,2,3,5,10,50], include_lowest=True)
        conv_by_campaign = (
            df.groupby(buckets, observed=False)["y_bool"].mean()
              .mul(100).round(2).reset_index()
        )
        conv_by_campaign.columns = ["bucket_campaign","tasa_%"]

    contacts_tbl = None
    subtitle_contacts = ""
    if "contact_ym" in df.columns:
        tmp = df.dropna(subset=["contact_ym"]).copy()
        if not tmp.empty:
            tmp["contact_ym"] = pd.to_datetime(tmp["contact_ym"])
            contacts_tbl = tmp.groupby("contact_ym").size().reset_index(name="contactos")
            subtitle_contacts = "(contact_ym)"
    if contacts_tbl is None:
        mcols = [c for c in df.columns if "month" in c.lower()]
        if mcols:
            mcols = [c for c in df.columns if "month" in c.lower()]
    if mcols:
        mc = mcols[0]
        tmp = df.dropna(subset=[mc]).copy()
        if not tmp.empty:
            mcat = month_key(tmp[mc])
            tmp["_m"] = pd.Categorical(mcat, categories=mcat.categories, ordered=True)
            ser = tmp.groupby("_m", observed=False).size()
            contacts_tbl = ser.reindex(tmp["_m"].cat.categories).fillna(0).reset_index()
            contacts_tbl.columns = ["month", "contactos"]
            subtitle_contacts = "(sin año)"

    md = []
    md.append("# Informe EDA — Bank Marketing\n")
    md.append(f"- Filas (merged): **{n_rows}**\n")
    md.append(f"- Columnas: **{n_cols}**\n")
    if pd.notna(conv_rate):
        md.append(f"- Tasa global de suscripción (y_bool=1): **{conv_rate:.2f}%**\n")
    md.append("\n---\n\n")

    md.append("## % de nulos por columna (Top 15)\n")
    md.append(df_to_md(nulls_tbl, index=False)); md.append("\n\n")

    md.append("## Top ocupaciones por conteo\n")
    md.append(df_to_md(top_jobs_count, index=False) if top_jobs_count is not None else "_Sin `job`_\n"); md.append("\n\n")

    md.append("## Top ocupaciones por tasa de suscripción\n")
    md.append(df_to_md(top_jobs_rate, index=False) if top_jobs_rate is not None else "_Sin `job` o `y_bool`_\n"); md.append("\n\n")

    md.append("## Tasa por decil de duración de llamada\n")
    md.append(df_to_md(conv_by_duration, index=False) if conv_by_duration is not None else "_No se pudo calcular_\n"); md.append("\n\n")

    md.append("## Tasa por buckets de `campaign`\n")
    md.append(df_to_md(conv_by_campaign, index=False) if conv_by_campaign is not None else "_No se pudo calcular_\n"); md.append("\n\n")

    md.append(f"## Contactos por mes {subtitle_contacts}\n")
    md.append(df_to_md(contacts_tbl, index=False) if contacts_tbl is not None else "_No hay columnas de mes disponibles_\n"); md.append("\n")

    (DATA_PRO / "informe_eda.md").write_text("\n".join(md), encoding="utf-8")

def build_dictionary():
    df = pd.read_csv(DATA_PRO / "bank_customers_merged.csv")
    DESCR = {
        "age":"Edad del cliente","job":"Ocupación","marital":"Estado civil","education":"Nivel educativo",
        "default":"Historial de impago (True/False/unknown)","housing":"Tiene hipoteca (True/False/unknown)",
        "loan":"Tiene préstamo personal (True/False/unknown)","contact":"Método de contacto",
        "duration":"Duración de la última llamada (s)","campaign":"# contactos en esta campaña",
        "pdays":"Días desde último contacto previo (NaN si no hubo)","previous":"# contactos previos",
        "poutcome":"Resultado de campaña anterior","emp.var.rate":"Tasa de variación del empleo",
        "cons.price.idx":"Índice de precios al consumidor","cons.conf.idx":"Índice de confianza del consumidor",
        "euribor3m":"Euríbor 3 meses","nr.employed":"# empleados","y":"Objetivo original (yes/no)",
        "y_bool":"Objetivo binario","date":"Fecha del contacto (si existe)","contact_month":"Mes de contacto (si existe)",
        "contact_year":"Año de contacto (si existe)","contact_ym":"Año-mes derivado (si existe)",
        "ID":"ID cliente (excel)","id_":"ID campaña","Income":"Ingreso anual (excel)",
        "Kidhome":"# niños en hogar (excel)","Teenhome":"# adolescentes en hogar (excel)",
        "NumWebVisitsMonth":"Visitas web/mes (excel)",
    }
    rows = []
    for c in df.columns:
        dtype = str(df[c].dtype)
        pct_null = round(df[c].isna().mean()*100, 2)
        examples = (
            ", ".join(df[c].dropna().astype(str).unique()[:5])
            if df[c].nunique(dropna=True) <= 10
            else ", ".join(df[c].dropna().astype(str).head(5).tolist())
        )
        desc = DESCR.get(c, "")
        rows.append([c, dtype, pct_null, examples, desc])

    dd_md = [
        "# Diccionario de datos\n",
        "| columna | dtype | % nulos | ejemplos | descripción |",
        "|:--|:--|--:|:--|:--|",
    ]
    for r in rows:
        dd_md.append(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} |")

    (DATA_PRO / "data_dictionary.md").write_text("\n".join(dd_md), encoding="utf-8")

if __name__ == "__main__":
    build_report()
    build_dictionary()
    print("Informe y diccionario generados en Data/Processed/")

