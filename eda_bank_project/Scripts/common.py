import hashlib, warnings
import pandas as pd
import numpy as np
warnings.filterwarnings("ignore", category=FutureWarning)

MONTH_ABB = ["jan","feb","mar","apr","may","jun","jul","aug","sep","oct","nov","dec"]

def file_hash(path, block_size=65536) -> str:
    if not path or not path.exists(): return ""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(block_size), b""): h.update(chunk)
    return h.hexdigest()

def to_bool_keep_unknown(series: pd.Series):
    YES = {"yes","y","si","sí","true","1","t","true",1}
    NO  = {"no","n","false","0","f","false",0}
    def cast(v):
        if pd.isna(v): return pd.NA
        s = str(v).strip().lower()
        if s in YES: return True
        if s in NO:  return False
        return "unknown"
    return series.map(cast)

def month_to_num_any(v):
    if pd.isna(v): return pd.NA
    s = str(v).strip().lower().replace(".", "")
    m = {k:i+1 for i,k in enumerate(MONTH_ABB)}
    if s.isdigit():
        n = int(s); return n if 1 <= n <= 12 else pd.NA
    return m.get(s[:3], pd.NA)

def month_key(series: pd.Series):
    s = (series.astype(str).str.strip().str.lower().str.replace(".","",regex=False))
    def conv(x):
        if x.isdigit():
            n = int(x); return MONTH_ABB[n-1] if 1<=n<=12 else np.nan
        return x[:3] if x[:3] in MONTH_ABB else np.nan
    return pd.Categorical(s.map(conv), categories=MONTH_ABB, ordered=True)

def df_to_md(df: pd.DataFrame, index=False):
    try: return df.to_markdown(index=index)
    except Exception: return df.to_string(index=index)