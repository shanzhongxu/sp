import yfinance as yf
import pandas as pd
from datetime import datetime

oil_data = yf.Ticker("CL=F")

now = datetime.now()
start_date = "2000-01-01"
end_date = now.strftime("%Y-%m-%d")

try:
    oil_history = oil_data.history(period="max", interval="1d", start=start_date, end=end_date)

    # 检查是否成功获取数据
    if oil_history.empty:
        raise ValueError("未获取到数据。")

    # 移除 datetime 对象的时区信息
    oil_history.index = oil_history.index.tz_localize(None)

except ValueError as e:
    print(f"获取数据出错：{e}")
else:
    # 将历史数据写入Excel文件
    file_path = '/Users/shanzhongxu/Downloads/oil_price_history.xlsx'
    oil_history.to_excel(file_path, sheet_name='Oil_Price_History')

    print(f"数据已写入到 {file_path} 文件中。")
