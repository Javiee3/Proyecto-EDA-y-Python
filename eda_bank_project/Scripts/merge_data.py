from config import DATA_PRO
import pandas as pd

def norm_id(s: pd.Series) -> pd.Series:
    s_num = pd.to_numeric(s, errors="coerce")
    out = pd.Series(index=s.index, dtype="string")
    mask = s_num.notna()
    out.loc[mask] = s_num.loc[mask].astype("Int64").astype("string")
    out.loc[~mask] = s.astype("string").str.strip()
    return out

def merge_bank_customers(df_bank: pd.DataFrame, df_cust: pd.DataFrame) -> pd.DataFrame:
    if df_cust.empty: return df_bank.copy()

    if "id_" not in df_bank.columns:
        for cand in ["ID","id","client_id"]:
            if cand in df_bank.columns:
                df_bank = df_bank.rename(columns={cand: "id_"})
                break
    if "ID" not in df_cust.columns:
        for cand in ["id_","id","client_id"]:
            if cand in df_cust.columns:
                df_cust = df_cust.rename(columns={cand: "ID"})
                break

    if "id_" in df_bank.columns and "ID" in df_cust.columns:
        df_bank["__key"] = norm_id(df_bank["id_"])
        df_cust["__key"] = norm_id(df_cust["ID"])
        df = df_bank.merge(df_cust, on="__key", how="left", suffixes=("", "_cust"))
        df.drop(columns=["__key"], inplace=True, errors="ignore")
        return df
    return df_bank.copy()

if __name__ == "__main__":
    b = pd.read_csv(DATA_PRO / "bank_clean.csv")
    try:
        c = pd.read_csv(DATA_PRO / "customers_clean.csv")
    except Exception:
        c = pd.DataFrame()
    df = merge_bank_customers(b, c)
    df.to_csv(DATA_PRO / "bank_customers_merged.csv", index=False)
    print("guardado: bank_customers_merged.csv", df.shape)
