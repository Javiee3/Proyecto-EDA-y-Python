from config import DATA_PRO, PLOTS
from load_data import load_bank, load_customers
from clean_data import clean_bank, clean_customers
from merge_data import merge_bank_customers
from eda_analysis import run_eda
from build_report import build_report, build_dictionary

def main():
    DATA_PRO.mkdir(parents=True, exist_ok=True)
    PLOTS.mkdir(parents=True, exist_ok=True)

    df_bank = load_bank()
    df_cust = load_customers()

    b = clean_bank(df_bank)
    c = clean_customers(df_cust)


    b.to_csv(DATA_PRO / "bank_clean.csv", index=False)
    if not c.empty:
        c.to_csv(DATA_PRO / "customers_clean.csv", index=False)

    if not c.empty:
        df = merge_bank_customers(b, c)
    else:
        df = b.copy()
    df.to_csv(DATA_PRO / "bank_customers_merged.csv", index=False)

    run_eda()

    build_report()
    build_dictionary()

    print("Pipeline completa. Revisa Data/Processed/ y Data/Processed/Plots/")


if __name__ == "__main__":
    main()
