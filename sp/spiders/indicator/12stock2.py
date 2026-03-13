import akshare as ak
import pandas as pd
import requests

def stock_hk_index_daily_em(symbol: str = "HSTECF2L") -> pd.DataFrame:
    url = "http://push2his.eastmoney.com/api/qt/stock/kline/get"
    params = {
        "secid": symbol,
        "klt": "101",  # 日频率
        "fqt": "1",
        "lmt": "10000",
        "end": "20500000",
        "iscca": "1",
        "fields1": "f1,f2,f3,f4,f5,f6,f7,f8",
        "fields2": "f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61,f62,f63,f64",
        "ut": "f057cbcbce2a86e2866ab8877db1d059",
        "forcect": "1",
    }
    r = requests.get(url, params=params)
    data_json = r.json()
    temp_df = pd.DataFrame([item.split(",") for item in data_json["data"]["klines"]])
    temp_df.columns = [
        "date",
        "open",
        "latest",
        "high",
        "low",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
    ]
    temp_df = temp_df[["date", "open", "high", "low", "latest"]]
    temp_df["open"] = pd.to_numeric(temp_df["open"], errors="coerce")
    temp_df["latest"] = pd.to_numeric(temp_df["latest"], errors="coerce")
    temp_df["high"] = pd.to_numeric(temp_df["high"], errors="coerce")
    temp_df["low"] = pd.to_numeric(temp_df["low"], errors="coerce")
    return temp_df

n225 = stock_hk_index_daily_em(symbol="100.N225")
n225.to_excel("/Users/shanzhongxu/Downloads/data/n225.xlsx")

SX5E = stock_hk_index_daily_em(symbol="100.SX5E")
SX5E.to_excel("/Users/shanzhongxu/Downloads/data/SX5E.xlsx")


