import yfinance as yf
import pandas as pd
import os

def fetch(symbol="0050.TW", start="2018-01-01", end=None):
    df = yf.download(symbol, start=start, end=end, progress=False)
    df = df.reset_index().rename(columns={"Date": "date"})
    df["date"] = pd.to_datetime(df["date"]).dt.tz_localize(None)
    return df

if __name__ == "__main__":
    # 取得專案根目錄
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # 組出 data 資料夾路徑
    data_dir = os.path.join(project_root, "data")
    
    # 若資料夾不存在，自動建立
    os.makedirs(data_dir, exist_ok=True)

    # 最終輸出路徑
    out = os.path.join(data_dir, "0050_prices.csv")

    df = fetch()
    df.to_csv(out, index=False)
    print(f"✅ Saved {out} ({len(df)} rows)")
