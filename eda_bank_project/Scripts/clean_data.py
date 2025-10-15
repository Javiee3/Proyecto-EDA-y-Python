from config import DATA_PRO
from common import to_bool_keep_unknown, month_to_num_any, month_key
import pandas as pd
import numpy as np

def clean_bank(df_bank: pd.DataFrame) -> pd.DataFrame:
    
    for col in ["Unnamed: 0", "unnamed: 0"]:
        if col in df_bank.columns:
            df_bank = df_bank.drop(columns=[col])

    for c in ["emp.var.rate","cons.price.idx","cons.conf.idx","euribor3m","nr.employed"]:
        if c in df_bank.columns:
            df_bank[c] = (df_bank[c].astype(str)
                                        .str.replace("\u00a0","",regex=False)
                                        .str.replace(",",".",regex=False)
                                        .str.strip())
            df_bank[c] = pd.to_numeric(df_bank[c], errors="coerce")

    for c in ["age","duration","campaign","pdays","previous","emp.var.rate",
              "cons.price.idx","cons.conf.idx","euribor3m","nr.employed","contact_year"]:
        if c in df_bank.columns:
            df_bank[c] = pd.to_numeric(df_bank[c], errors="coerce")

    if "pdays" in df_bank.columns:
        df_bank["pdays"] = df_bank["pdays"].replace({999: np.nan})


    if "y" in df_bank.columns:
        df_bank["y_bool"] = to_bool_keep_unknown(df_bank["y"])
        df_bank.loc[df_bank["y_bool"] == "unknown", "y_bool"] = pd.NA

    for c in ["default","housing","loan"]:
        if c in df_bank.columns:
            df_bank[c] = to_bool_keep_unknown(df_bank[c])

    if "date" in df_bank.columns:
        df_bank["date"] = pd.to_datetime(df_bank["date"], format="%Y-%m-%d", errors="coerce")

    month_candidates = [c for c in df_bank.columns if "month" in c.lower()]
    if "contact_year" in df_bank.columns and month_candidates:
        mcol = month_candidates[0]
        m = pd.to_numeric(df_bank[mcol].map(month_to_num_any), errors="coerce")
        y = pd.to_numeric(df_bank["contact_year"], errors="coerce")
        ymd = pd.DataFrame({"year": y, "month": m, "day": 1})
        df_bank["contact_ym"] = pd.to_datetime(ymd, errors="coerce")
    elif month_candidates:
        mcol = month_candidates[0]
        df_bank["contact_month_name"] = month_key(df_bank[mcol])

    return df_bank

def clean_customers(df_cust: pd.DataFrame) -> pd.DataFrame:
    if df_cust.empty: return df_cust
    for col in ["Unnamed: 0", "unnamed: 0"]:
        if col in df_cust.columns:
            df_cust = df_cust.drop(columns=[col])
    for c in ["Income","Kidhome","Teenhome","NumWebVisitsMonth"]:
        if c in df_cust.columns:
            df_cust[c] = pd.to_numeric(df_cust[c], errors="coerce")
    if "Dt_Customer" in df_cust.columns:
        df_cust["Dt_Customer"] = pd.to_datetime(df_cust["Dt_Customer"], errors="coerce")
    return df_cust

if __name__ == "__main__":
    from load_data import load_bank, load_customers
    b = clean_bank(load_bank()); c = clean_customers(load_customers())
    b.to_csv(DATA_PRO / "bank_clean.csv", index=False)
    if not c.empty:
        c.to_csv(DATA_PRO / "customers_clean.csv", index=False)
    print("guardado: bank_clean.csv", "| customers_clean.csv" if not c.empty else "| sin excel clientes")