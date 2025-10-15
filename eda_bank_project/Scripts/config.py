from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]

DATA_RAW = PROJECT / "Data" / "Raw"
DATA_PRO = PROJECT / "Data" / "Processed"
PLOTS    = DATA_PRO / "Plots"

BANK_CSV  = DATA_RAW / "bank-additional.csv"
CUST_XLSX = DATA_RAW / "customer-details.xlsx"

DATA_PRO.mkdir(parents=True, exist_ok=True)
PLOTS.mkdir(parents=True, exist_ok=True)