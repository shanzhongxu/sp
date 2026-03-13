import requests
import pandas as pd
from datetime import datetime
import json
"""
美国 消费者物价指数年率
https://data.eastmoney.com/cjsj/foreign_0_12.html
"""
def fetch_data(page_number=1):
    url = "https://datacenter-web.eastmoney.com/api/data/v1/get"
    params = {
        "callback": "datatable377263",
        "reportName": "RPT_ECONOMICVALUE_USA",
        "columns": "ALL",
        "filter":'(INDICATOR_ID="EMG00000733")',
        "pageNumber": page_number,
        "pageSize": 20,
        "sortColumns": "REPORT_DATE",
        "sortTypes": "-1",
        "source": "WEB",
        "client": "WEB",
        "p": 1,
        "pageNo": 1,
        "pageNum": 1,
        "_": "1704878621607"
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.text
    else:
        return None
def parse_data(raw_data):
    try:
        # 提取JSON字符串
        json_str = raw_data.split("datatable377263(")[-1].rstrip(');')
        # 尝试解析JSON字符串
        json_data = json.loads(json_str)
        if json_data and 'result' in json_data and 'data' in json_data['result']:
            return json_data['result']['data']
        else:
            return []
    except json.JSONDecodeError as e:
        print(f"JSON解析错误: {e}")
        return []
    except Exception as e:
        print(f"解析数据时发生未知错误: {e}")
        return []
def filter_data(data):
    filtered_data = [item for item in data if datetime.strptime(item['REPORT_DATE'], '%Y-%m-%d %H:%M:%S') >= datetime(2023, 1, 1)]
    return filtered_data

def main():
    page_number = 1
    all_data = []

    while True:
        raw_data = fetch_data(page_number)
        if raw_data:
            data = parse_data(raw_data)
            if not data:  # If no data is returned, we've reached the end
                break
            filtered_data = filter_data(data)
            if not filtered_data:
                break
            all_data.extend(filtered_data)
            page_number += 1
        else:
            break

    df = pd.DataFrame(all_data)
    excelPath = "/Users/shanzhongxu/Downloads/data/"
    df.to_excel(excelPath+'美国消费者物价指数年率.xlsx', index=False)

main()
