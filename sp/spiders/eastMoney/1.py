import requests
import pandas as pd
from datetime import datetime
import json
"""
中国企业商品价格指数
https://data.eastmoney.com/cjsj/qyspjg.html
"""
def fetch_data(page_number=1):
    url = "https://datacenter-web.eastmoney.com/api/data/v1/get"
    params = {
        "callback": "datatable3759530",
        "columns": "REPORT_DATE,TIME,BASE,BASE_SAME,BASE_SEQUENTIAL,FARM_BASE,FARM_BASE_SAME,FARM_BASE_SEQUENTIAL,MINERAL_BASE,MINERAL_BASE_SAME,MINERAL_BASE_SEQUENTIAL,ENERGY_BASE,ENERGY_BASE_SAME,ENERGY_BASE_SEQUENTIAL",
        "pageNumber": page_number,
        "pageSize": 20,
        "sortColumns": "REPORT_DATE",
        "sortTypes": "-1",
        "source": "WEB",
        "client": "WEB",
        "reportName": "RPT_ECONOMY_GOODS_INDEX",
        "p": 1,
        "pageNo": 1,
        "pageNum": 1,
        "_": "1704878626860"
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.text
    else:
        return None

def parse_data(raw_data):
    try:
        json_str = raw_data.split("datatable3759530(")[-1].rstrip(');')
        json_data = json.loads(json_str)
        if json_data is None:
            print("解析错误：返回的JSON数据为空")
            return []

        result = json_data.get('result')
        if result is None:
            print("解析错误：JSON中没有找到'result'键")
            return []

        data = result.get('data')
        if data is None:
            print("解析错误：'result'键中没有找到'data'键")
            return []

        return data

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
    df.to_excel(excelPath+'中国企业商品价格指数.xlsx', index=False)

main()
