import os
import importlib
# 设置包的目录
package_directory = '/Users/shanzhongxu/PycharmProjects/sp/sp/spiders/eastMoney'

# 遍历目录中的每个文件
for filename in os.listdir(package_directory):
    if filename.endswith('.py') and filename != '__init__.py':
        module_name = filename[:-3]  # 移除.py后缀获取模块名
        module_path = f"sp.spiders.eastMoney.{module_name}"

        # 动态导入模块
        module = importlib.import_module(module_path)

        # 执行模块中的函数或方法
        # 例如，如果每个模块都有一个名为'main'的函数，可以这样调用它：
        if hasattr(module, 'main'):
            module.main()

#
# """
# 东方财富数据事例
# """
# def macro_china_real_estate() -> pd.DataFrame:
#     """
#     国房景气指数
#     http://data.eastmoney.com/cjsj/hyzs_list_EMM00121987.html
#     :return: 国房景气指数
#     :rtype: pandas.DataFrame
#     """
#     url = "https://datacenter-web.eastmoney.com/api/data/v1/get"
#     headers = {
#         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/81.0.4044.138 Safari/537.36",
#     }
#     params = {
#         "sortColumns": "REPORT_DATE",
#         "sortTypes": "-1",
#         "pageSize": "1000",
#         "pageNumber": "1",
#         "reportName": "RPT_ECONOMICVALUE_USA",
#         "columns": "ALL",
#         "filter": '(INDICATOR_ID="EMG00000733")',
#         "source": "WEB",
#         "client": "WEB",
#     }
#     r = requests.get(url, params=params, headers=headers)
#     data_json = r.json()
#
#     return data_json
#
