import yfinance as yf
import pandas as pd
from datetime import datetime


# 设置金价数据的起始日期和结束日期（可以根据你的需求修改）
now = datetime.now()
start_date = "2000-01-01"
date_only_string = now.strftime("%Y-%m-%d")

try:
    gold_data = yf.Ticker("GC=F")

    gold_history = gold_data.history(period="max", interval="1d", start=start_date, end=date_only_string)
    print(gold_history)
except ValueError as e:
    print(f"获取数据出错：{e}")
else:
    # 移除时区信息
    if gold_history.index.tz is not None:
        gold_history.index = gold_history.index.tz_localize(None)

    # 将历史数据写入Excel文件
    gold_history.to_excel('/Users/shanzhongxu/Downloads/gold_price_history.xlsx', sheet_name='gold_price_history', index=True)

    print("数据已写入到 gold_price_history.xlsx 文件中。")
