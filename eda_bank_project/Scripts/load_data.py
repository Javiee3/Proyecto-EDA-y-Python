from config import BANK_CSV, CUST_XLSX
import pandas as pd

def load_bank():
    return pd.read_csv(BANK_CSV)

def load_customers():
    try:
        xls = pd.ExcelFile(CUST_XLSX, engine="openpyxl")
        frames = [pd.read_excel(CUST_XLSX, sheet_name=sh, engine="openpyxl").assign(source_sheet=sh)
                  for sh in xls.sheet_names]
        return pd.concat(frames, ignore_index=True)
    except Exception:
        return pd.DataFrame()

if __name__ == "__main__":
    b = load_bank(); c = load_customers()
    print("bank:", b.shape, "| customers:", c.shape)