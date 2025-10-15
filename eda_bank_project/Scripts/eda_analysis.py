from config import DATA_PRO, PLOTS
from common import month_key
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def save_hist(series: pd.Series, title: str, fname: str, bins: int = 30, xlabel: str = "") -> None:
    s = series.dropna().to_numpy()
    if s.size == 0:
        return
    fig, ax = plt.subplots()
    ax.hist(s, bins=bins)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Frecuencia")
    fig.tight_layout()
    fig.savefig(PLOTS / fname, bbox_inches="tight")
    plt.close(fig)


def save_bar(series: pd.Series, title: str, fname: str, xlabel: str = "") -> None:
    vc = series.dropna().astype(str).value_counts().head(15)
    if vc.empty:
        return
    x_labels = list(vc.index.tolist())
    heights = vc.to_numpy()
    fig, ax = plt.subplots()
    ax.bar(x_labels, heights)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Conteo")
    ax.set_xticklabels(x_labels, rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(PLOTS / fname, bbox_inches="tight")
    plt.close(fig)


def run_eda() -> None:
    df = pd.read_csv(DATA_PRO / "bank_customers_merged.csv")

    desc = df.select_dtypes(include=["number"]).describe().T
    desc.to_csv(DATA_PRO / "descriptives_numeric.csv")

    if "age" in df.columns:
        save_hist(df["age"], "Distribución de edad", "hist_age.png", xlabel="Edad")

    if "duration" in df.columns:
        save_hist(df["duration"], "Duración llamada (s)", "hist_duration.png", xlabel="Segundos")

    if "job" in df.columns:
        save_bar(df["job"], "Top ocupaciones", "bar_job_top15.png", xlabel="Job")

    num_df = df.select_dtypes(include=["number"]).dropna(axis=1, how="all")
    if num_df.shape[1] >= 2:
        corr = num_df.corr(numeric_only=True)
        cols = list(corr.columns)
        fig, ax = plt.subplots()
        im = ax.imshow(corr.to_numpy(), interpolation="nearest", aspect="auto")
        ax.set_title("Matriz de correlación (numérica)")
        ax.set_xticks(list(range(len(cols))))
        ax.set_yticks(list(range(len(cols))))
        ax.set_xticklabels(cols, rotation=90)
        ax.set_yticklabels(cols)
        fig.colorbar(im, ax=ax)
        fig.tight_layout()
        fig.savefig(PLOTS / "corr_matrix.png", bbox_inches="tight")
        plt.close(fig)

    if {"y_bool", "duration"}.issubset(df.columns):
        try:
            bins = pd.qcut(df["duration"], q=10, duplicates="drop")
            conv = df.groupby(bins, observed=False)["y_bool"].mean().mul(100)  # %
            if not conv.empty:
                x_labels = [str(i) for i in conv.index.astype(str).tolist()]
                heights = conv.to_numpy()
                fig, ax = plt.subplots()
                ax.bar(x_labels, heights)
                ax.set_title("Tasa de suscripción por decil de duración")
                ax.set_xlabel("Decil de duración")
                ax.set_ylabel("Tasa (%)")
                ax.set_xticklabels(x_labels, rotation=45, ha="right")
                fig.tight_layout()
                fig.savefig(PLOTS / "rate_by_duration_deciles.png", bbox_inches="tight")
                plt.close(fig)
        except Exception:
            pass

    if {"y_bool", "campaign"}.issubset(df.columns):
        buckets = pd.cut(df["campaign"], bins=[0, 1, 2, 3, 5, 10, 50], include_lowest=True)
        conv2 = df.groupby(buckets, observed=False)["y_bool"].mean().mul(100)
        if not conv2.empty:
            x_labels = [str(i) for i in conv2.index.astype(str).tolist()]
            heights = conv2.to_numpy()
            fig, ax = plt.subplots()
            ax.bar(x_labels, heights)
            ax.set_title("Tasa de suscripción vs # contactos (buckets)")
            ax.set_xlabel("# contactos (buckets)")
            ax.set_ylabel("Tasa (%)")
            ax.set_xticklabels(x_labels, rotation=45, ha="right")
            fig.tight_layout()
            fig.savefig(PLOTS / "rate_by_campaign_buckets.png", bbox_inches="tight")
            plt.close(fig)

    if "contact_ym" in df.columns and pd.to_datetime(df["contact_ym"], errors="coerce").notna().any():
        ts = df.dropna(subset=["contact_ym"]).copy()
        ts["contact_ym"] = pd.to_datetime(ts["contact_ym"])
        ser = ts.groupby("contact_ym").size()
        if not ser.empty:
            fig, ax = plt.subplots()
            ax.plot(ser.index.to_numpy(), ser.to_numpy())
            ax.set_title("Contactos por mes (contact_ym)")
            ax.set_xlabel("Mes")
            ax.set_ylabel("# Contactos")
            fig.autofmt_xdate()
            fig.tight_layout()
            fig.savefig(PLOTS / "contacts_by_month.png", bbox_inches="tight")
            plt.close(fig)
    else:
        mcols = [c for c in df.columns if "month" in c.lower()]
        if mcols:
            mc = mcols[0]
            tmp = df.dropna(subset=[mc]).copy()
            if not tmp.empty:
                mcat = month_key(tmp[mc])
                tmp["_m"] = pd.Categorical(mcat, categories=mcat.categories, ordered=True)
                ser = tmp.groupby("_m", observed=False).size()
                idx = list(tmp["_m"].cat.categories)
                vals = ser.reindex(idx).fillna(0).to_numpy()
                x_labels = [str(x) for x in idx]
                fig, ax = plt.subplots()
                ax.bar(x_labels, vals)
                ax.set_title("Contactos por mes (sin año)")
                ax.set_xlabel("Mes")
                ax.set_ylabel("# Contactos")
                ax.set_xticklabels(x_labels, rotation=0)
                fig.tight_layout()
                fig.savefig(PLOTS / "contacts_by_month_no_year.png", bbox_inches="tight")
                plt.close(fig)


if __name__ == "__main__":
    run_eda()
    print("EDA: descriptivos y plots listos en Data/Processed/")

