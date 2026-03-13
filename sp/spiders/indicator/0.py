import akshare as ak
import yfinance as yf
from datetime import datetime
import time
import json
import requests
import pandas as pd


excelPath = "/Users/shanzhongxu/Downloads/data/";

macro_china_gdp_yearly_df = ak.macro_china_gdp_yearly()
macro_china_gdp_yearly_df.to_excel(excelPath + '中国GDP年率.xlsx')

macro_usa_gdp_monthly_se = ak.macro_usa_gdp_monthly()
macro_usa_gdp_monthly_se.to_excel(excelPath + '美国GDP月率.xlsx')

macro_china_cpi_monthly_df = ak.macro_china_cpi_monthly()
macro_china_cpi_monthly_df.to_excel(excelPath + '中国CPI月率.xlsx')

macro_china_cpi_yearly_df = ak.macro_china_cpi_yearly()
macro_china_cpi_yearly_df.to_excel(excelPath + '中国CPI年率.xlsx')

macro_usa_ppi_se = ak.macro_usa_ppi()
macro_usa_ppi_se.to_excel(excelPath + '美国PPI.xlsx')

macro_china_ppi_yearly_df = ak.macro_china_ppi_yearly()
macro_china_ppi_yearly_df.to_excel(excelPath + '中国PPI年率.xlsx')

macro_china_trade_balance_df = ak.macro_china_trade_balance()
macro_china_trade_balance_df.to_excel(excelPath + '美国PPI.xlsx')

macro_china_fx_reserves_yearly_df = ak.macro_china_foreign_exchange_gold()
macro_china_fx_reserves_yearly_df.to_excel(excelPath + '中国外汇储备.xlsx')

now = datetime.now()
end_date = now.strftime("%Y%m%d")
currency_boc_sina_df = ak.currency_boc_sina(symbol="美元", start_date="20230101", end_date=end_date)
currency_boc_sina_df.to_excel(excelPath + '外汇历史.xlsx')


macro_usa_non_farm_se = ak.macro_usa_non_farm()
macro_usa_non_farm_se.to_excel(excelPath + '美国非农.xlsx')

macro_usa_unemployment_rate_se = ak.macro_usa_unemployment_rate()
macro_usa_unemployment_rate_se.to_excel(excelPath + '中国失业率.xlsx')

macro_china_consumer_goods_retail_df = ak.macro_china_consumer_goods_retail()
macro_china_consumer_goods_retail_df.to_excel(excelPath + '中国社会消费品零售额.xlsx')

macro_usa_retail_sales_se = ak.macro_usa_retail_sales()
macro_usa_retail_sales_se.to_excel(excelPath + '美国零售销售月率.xlsx')

macro_china_industrial_production_yoy_df = ak.macro_china_industrial_production_yoy()
macro_china_industrial_production_yoy_df.to_excel(excelPath + '中国规模以上工业增加值年率.xlsx')

macro_usa_industrial_production_se = ak.macro_usa_industrial_production()
macro_usa_industrial_production_se.to_excel(excelPath + '美国工业产出月率.xlsx')

#
now = datetime.now()
date_only_string = now.strftime("%Y-%m-%d")
# print("当前日期：", date_only_string)
oil_data = yf.Ticker("CL=F")
start_date = "2000-01-01"
end_date = date_only_string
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
    oil_history.to_excel(excelPath+'/国际油价历史.xlsx', sheet_name='国际油价', index=True)



try:
    gold_data = yf.Ticker("GC=F")
    gold_history = gold_data.history(period="max", interval="1d", start=start_date, end=end_date)
except ValueError as e:
    print(f"获取数据出错：{e}")
else:
    # 移除时区信息
    if gold_history.index.tz is not None:
        gold_history.index = gold_history.index.tz_localize(None)

    # 将历史数据写入Excel文件
    gold_history.to_excel(excelPath+'国际金价历史.xlsx', sheet_name='国际金价历史')


macro_china_hgjck_df = ak.macro_china_hgjck()
macro_china_hgjck_df.to_excel(excelPath + '获取宏观中国进出口数据.xlsx')

macro_china_reserve_requirement_ratio = ak.macro_china_reserve_requirement_ratio()
macro_china_reserve_requirement_ratio.to_excel(excelPath + '存款准备金率.xlsx')

macro_china_lpr_df = ak.macro_china_lpr()
macro_china_lpr_df.to_excel(excelPath + '中国LPR.xlsx')

macro_bank_usa_interest_rate_df = ak.macro_bank_usa_interest_rate()
macro_bank_usa_interest_rate_df.to_excel(excelPath + '美国LPR.xlsx')


JS_CHINA_PMI_YEARLY_URL = (
    "https://cdn.jin10.com/dc/reports/dc_chinese_manufacturing_pmi_all.js?v={}&_={}"
)

# 金十数据中心-经济指标-中国-产业指标-官方制造业PMI
def macro_china_pmi_yearly() -> pd.DataFrame:
    """
    中国年度 PMI 数据, 数据区间从20050201-至今
    https://datacenter.jin10.com/reportType/dc_chinese_manufacturing_pmi
    https://cdn.jin10.com/dc/reports/dc_chinese_manufacturing_pmi_all.js?v=1578817858
    :return: pandas.Series
    """
    t = time.time()
    res = requests.get(
        JS_CHINA_PMI_YEARLY_URL.format(
            str(int(round(t * 1000))), str(int(round(t * 1000)) + 90)
        )
    )
    json_data = json.loads(res.text[res.text.find("{"): res.text.rfind("}") + 1])
    date_list = [item["date"] for item in json_data["list"]]
    value_list = [item["datas"]["中国官方制造业PMI报告"] for item in json_data["list"]]
    value_df = pd.DataFrame(value_list)
    value_df.columns = json_data["kinds"]
    value_df.index = pd.to_datetime(date_list)
    temp_df = value_df["今值"]
    url = "https://datacenter-api.jin10.com/reports/list_v2"
    params = {
        "max_date": "",
        "category": "ec",
        "attr_id": "65",
        "_": str(int(round(t * 1000))),
    }
    headers = {
        "accept": "*/*",
        "accept-encoding": "gzip, deflate, br",
        "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
        "cache-control": "no-cache",
        "origin": "https://datacenter.jin10.com",
        "pragma": "no-cache",
        "referer": "https://datacenter.jin10.com/reportType/dc_usa_michigan_consumer_sentiment",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36",
        "x-app-id": "rU6QIu7JHe2gOUeR",
        "x-csrf-token": "",
        "x-version": "1.0.0",
    }
    r = requests.get(url, params=params, headers=headers)
    temp_se = pd.DataFrame(r.json()["data"]["values"]).iloc[:, :2]
    temp_se.index = pd.to_datetime(temp_se.iloc[:, 0])
    temp_se = temp_se.iloc[:, 1]
    temp_df = pd.concat([temp_df, temp_se])
    temp_df.dropna(inplace=True)
    temp_df.sort_index(inplace=True)
    temp_df = temp_df.reset_index()
    temp_df.drop_duplicates(subset="index", inplace=True)
    temp_df.set_index("index", inplace=True)
    temp_df = temp_df.squeeze()
    temp_df.name = "pmi"
    temp_df = temp_df.astype(float)
    return temp_df


macro_china_pmi_yearly_df = macro_china_pmi_yearly()
macro_china_pmi_yearly_df.to_excel(excelPath+"中国-产业指标-官方制造业PMI.xlsx")



# 金十数据中心-经济指标-中国-产业指标-财新服务业PMI
JS_CHINA_CX_SERVICE_PMI_YEARLY_URL = "https://cdn.jin10.com/dc/reports/dc_chinese_caixin_services_pmi_all.js?v={}&_={}"

def macro_china_cx_services_pmi_yearly() -> pd.DataFrame:
    """
    中国财新服务业PMI报告, 数据区间从 20120405-至今
    https://datacenter.jin10.com/reportType/dc_chinese_caixin_services_pmi
    https://cdn.jin10.com/dc/reports/dc_chinese_caixin_services_pmi_all.js?v=1578818109
    :return: pandas.Series
    """
    t = time.time()
    res = requests.get(
        JS_CHINA_CX_SERVICE_PMI_YEARLY_URL.format(
            str(int(round(t * 1000))), str(int(round(t * 1000)) + 90)
        )
    )
    json_data = json.loads(res.text[res.text.find("{"): res.text.rfind("}") + 1])
    date_list = [item["date"] for item in json_data["list"]]
    value_list = [item["datas"]["中国财新服务业PMI报告"] for item in json_data["list"]]
    value_df = pd.DataFrame(value_list)
    value_df.columns = json_data["kinds"]
    value_df.index = pd.to_datetime(date_list)
    temp_df = value_df["今值"]
    url = "https://datacenter-api.jin10.com/reports/list_v2"
    params = {
        "max_date": "",
        "category": "ec",
        "attr_id": "67",
        "_": str(int(round(t * 1000))),
    }
    headers = {
        "accept": "*/*",
        "accept-encoding": "gzip, deflate, br",
        "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
        "cache-control": "no-cache",
        "origin": "https://datacenter.jin10.com",
        "pragma": "no-cache",
        "referer": "https://datacenter.jin10.com/reportType/dc_usa_michigan_consumer_sentiment",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36",
        "x-app-id": "rU6QIu7JHe2gOUeR",
        "x-csrf-token": "",
        "x-version": "1.0.0",
    }
    r = requests.get(url, params=params, headers=headers)
    temp_se = pd.DataFrame(r.json()["data"]["values"]).iloc[:, :2]
    temp_se.index = pd.to_datetime(temp_se.iloc[:, 0])
    temp_se = temp_se.iloc[:, 1]
    temp_df = pd.concat([temp_df, temp_se])
    temp_df.dropna(inplace=True)
    temp_df.sort_index(inplace=True)
    temp_df = temp_df.reset_index()
    temp_df.drop_duplicates(subset="index", inplace=True)
    temp_df.set_index("index", inplace=True)
    temp_df = temp_df.squeeze()
    temp_df.name = "cx_services_pmi"
    temp_df = temp_df.astype(float)
    return temp_df

macro_china_cx_services_pmi_yearly = macro_china_cx_services_pmi_yearly()
macro_china_cx_services_pmi_yearly.to_excel(excelPath+"中国-产业指标-财新服务业PMI.xlsx")

macro_usa_pmi_se = ak.macro_usa_pmi()
macro_usa_pmi_se.to_excel(excelPath+"美国Markit制造业PMI初值报告.xlsx")

macro_usa_ism_pmi_se = ak.macro_usa_ism_pmi()
macro_usa_ism_pmi_se.to_excel(excelPath+"美国ISM制造业PMI报告.xlsx")

macro_usa_ism_non_pmi_se = ak.macro_usa_ism_non_pmi()
macro_usa_ism_non_pmi_se.to_excel(excelPath+"美国ISM非制造业PMI报告.xlsx")

macro_china_gdzctz = ak.macro_china_gdzctz()
macro_china_gdzctz.to_excel(excelPath+"中国城镇固定资产投资.xlsx", sheet_name='macro_china_gdzctz')

macro_china_industrial_production_yoy_df = ak.macro_china_industrial_production_yoy()
macro_china_industrial_production_yoy_df.to_excel(excelPath+"中国-产业指标-规模以上工业增加值年率.xlsx", sheet_name='macro_china_gdzctz')

macro_usa_nahb_house_market_index = ak.macro_usa_nahb_house_market_index()
macro_usa_nahb_house_market_index.to_excel(excelPath+"美国NAHB房产市场指数报告.xlsx", sheet_name='macro_china_gdzctz')

macro_usa_nfib_small_business = ak.macro_usa_nfib_small_business()
macro_usa_nfib_small_business.to_excel(excelPath+"美国NFIB小型企业信心指数报告.xlsx", sheet_name='macro_china_gdzctz')

macro_usa_cb_consumer_confidence = ak.macro_usa_cb_consumer_confidence()
macro_usa_cb_consumer_confidence.to_excel(excelPath+"美国谘商会消费者信心指数报告.xlsx", sheet_name='macro_china_gdzctz')

macro_china_exports_yoy_df = ak.macro_china_exports_yoy()
macro_china_exports_yoy_df.to_excel(excelPath+"中国以美元计算出口年率.xlsx", sheet_name='1')

macro_china_imports_yoy_df = ak.macro_china_imports_yoy()
macro_china_imports_yoy_df.to_excel(excelPath+"中国以美元计算进口年率.xlsx", sheet_name='1')

macro_china_cx_services_pmi_yearly_df = ak.macro_china_cx_services_pmi_yearly()
macro_china_cx_services_pmi_yearly_df.to_excel(excelPath+"财新服务业PMI.xlsx", sheet_name='1')

macro_china_non_man_pmi_df = ak.macro_china_non_man_pmi()
macro_china_non_man_pmi_df.to_excel(excelPath+"中国官方非制造业PMI.xlsx", sheet_name='1')

macro_china_m2_yearly_df = ak.macro_china_m2_yearly()
macro_china_m2_yearly_df.to_excel(excelPath+"M2货币供应年率.xlsx", sheet_name='1')

macro_china_market_margin_sz_df = ak.macro_china_market_margin_sz()
macro_china_market_margin_sz_df.to_excel(excelPath+"深圳融资融券报告.xlsx", sheet_name='1')

macro_china_market_margin_sh_df = ak.macro_china_market_margin_sh()
macro_china_market_margin_sh_df.to_excel(excelPath+"上海融资融券报告.xlsx", sheet_name='1')

macro_usa_personal_spending_se = ak.macro_usa_personal_spending()
macro_usa_personal_spending_se.to_excel(excelPath+"美国个人支出月率报告.xlsx", sheet_name='1')

macro_usa_import_price_se = ak.macro_usa_import_price()
macro_usa_import_price_se.to_excel(excelPath+"美国进口物价指数报告.xlsx", sheet_name='1')

macro_usa_export_price_se = ak.macro_usa_export_price()
macro_usa_export_price_se.to_excel(excelPath+"美国出口价格指数报告.xlsx", sheet_name='1')

macro_usa_job_cuts_se = ak.macro_usa_job_cuts()
macro_usa_job_cuts_se.to_excel(excelPath+"美国挑战者企业裁员人数报告.xlsx", sheet_name='1')

macro_usa_adp_employment_se = ak.macro_usa_adp_employment()
macro_usa_adp_employment_se.to_excel(excelPath+"美国ADP就业人数报告.xlsx", sheet_name='1')

macro_usa_core_pce_price_se = ak.macro_usa_core_pce_price()
macro_usa_core_pce_price_se.to_excel(excelPath+"美国核心PCE物价指数年率报告.xlsx", sheet_name='1')

macro_usa_real_consumer_spending_se = ak.macro_usa_real_consumer_spending()
macro_usa_real_consumer_spending_se.to_excel(excelPath+"美国实际个人消费支出季率初值报告.xlsx", sheet_name='1')

macro_usa_current_account_se = ak.macro_usa_current_account()
macro_usa_current_account_se.to_excel(excelPath+"美国经常帐报告.xlsx", sheet_name='1')

macro_usa_rig_count_df = ak.macro_usa_rig_count()
macro_usa_rig_count_df.to_excel(excelPath+"贝克休斯钻井报告.xlsx", sheet_name='1')

macro_usa_api_crude_stock_se = ak.macro_usa_api_crude_stock()
macro_usa_api_crude_stock_se.to_excel(excelPath+"美国API原油库存报告.xlsx", sheet_name='1')

macro_usa_pmi_se = ak.macro_usa_pmi()
macro_usa_pmi_se.to_excel(excelPath+"美国Markit制造业PMI初值报告.xlsx", sheet_name='1')

macro_usa_durable_goods_orders_se = ak.macro_usa_durable_goods_orders()
macro_usa_durable_goods_orders_se.to_excel(excelPath+"美国耐用品订单月率报告.xlsx", sheet_name='1')

macro_usa_factory_orders_se = ak.macro_usa_factory_orders()
macro_usa_factory_orders_se.to_excel(excelPath+"美国工厂订单月率报告.xlsx", sheet_name='1')

macro_usa_services_pmi_se = ak.macro_usa_services_pmi()
macro_usa_services_pmi_se.to_excel(excelPath+"美国Markit服务业PMI初值报告.xlsx", sheet_name='1')

macro_usa_business_inventories_se = ak.macro_usa_business_inventories()
macro_usa_business_inventories_se.to_excel(excelPath+"美国商业库存月率报告.xlsx", sheet_name='1')

macro_usa_new_home_sales_se = ak.macro_usa_new_home_sales()
macro_usa_new_home_sales_se.to_excel(excelPath+"美国营建许可总数报告.xlsx", sheet_name='1')

macro_usa_exist_home_sales_se = ak.macro_usa_exist_home_sales()
macro_usa_exist_home_sales_se.to_excel(excelPath+"美国成屋销售总数年化报告.xlsx", sheet_name='1')

macro_usa_house_price_index_se = ak.macro_usa_house_price_index()
macro_usa_house_price_index_se.to_excel(excelPath+"美国FHFA房价指数月率报告.xlsx", sheet_name='1')

macro_usa_spcs20_se = ak.macro_usa_spcs20()
macro_usa_spcs20_se.to_excel(excelPath+"美国SP-CS20座大城市房价指数年率报告.xlsx", sheet_name='1')

macro_usa_pending_home_sales_se = ak.macro_usa_pending_home_sales()
macro_usa_pending_home_sales_se.to_excel(excelPath+"美国成屋签约销售指数月率报告.xlsx", sheet_name='1')

macro_usa_michigan_consumer_sentiment_se = ak.macro_usa_michigan_consumer_sentiment()
macro_usa_michigan_consumer_sentiment_se.to_excel(excelPath+"美国密歇根大学消费者信心指数初值报告.xlsx", sheet_name='1')

macro_usa_eia_crude_rate_se = ak.macro_usa_eia_crude_rate()
macro_usa_eia_crude_rate_se.to_excel(excelPath+"美国EIA原油库存报告.xlsx", sheet_name='1')

macro_usa_initial_jobless_se = ak.macro_usa_initial_jobless()
macro_usa_initial_jobless_se.to_excel(excelPath+"美国初请失业金人数报告.xlsx", sheet_name='1')

macro_usa_crude_inner_df = ak.macro_usa_crude_inner()
macro_usa_crude_inner_df.to_excel(excelPath+"美国原油产量报告.xlsx", sheet_name='1')

macro_china_ppi_df = ak.macro_china_ppi()
macro_china_ppi_df.to_excel(excelPath+"工业品出厂价格指数.xlsx", sheet_name='1')

macro_china_enterprise_boom_index_df = ak.macro_china_enterprise_boom_index()
macro_china_enterprise_boom_index_df.to_excel(excelPath+"企业景气及企业家信心指数.xlsx", sheet_name='1')

macro_china_national_tax_receipts_df = ak.macro_china_national_tax_receipts()
macro_china_national_tax_receipts_df.to_excel(excelPath+"全国税收收入.xlsx", sheet_name='1')

macro_china_new_financial_credit_df = ak.macro_china_new_financial_credit()
macro_china_new_financial_credit_df.to_excel(excelPath+"新增信贷数据.xlsx", sheet_name='1')

macro_china_czsr_df = ak.macro_china_czsr()
macro_china_czsr_df.to_excel(excelPath+"财政收入.xlsx", sheet_name='1')

macro_china_whxd_df = ak.macro_china_whxd()
macro_china_whxd_df.to_excel(excelPath+"外汇贷款数据.xlsx", sheet_name='1')

macro_china_wbck_df = ak.macro_china_wbck()
macro_china_wbck_df.to_excel(excelPath+"本外币存款.xlsx", sheet_name='1')

macro_china_money_supply_df = ak.macro_china_money_supply()
macro_china_money_supply_df.to_excel(excelPath+"中国货币供应量.xlsx", sheet_name='1')

macro_usa_core_cpi_monthly_df = ak.macro_usa_core_cpi_monthly()
macro_usa_core_cpi_monthly_df.to_excel(excelPath+"美国核心CPI月率报告.xlsx", sheet_name='1')

macro_usa_ppi_se = ak.macro_usa_ppi()
macro_usa_ppi_se.to_excel(excelPath+"美国生产者物价指数(PPI)报告.xlsx", sheet_name='1')

macro_usa_core_ppi_se = ak.macro_usa_core_ppi()
macro_usa_core_ppi_se.to_excel(excelPath+"美国核心生产者物价指数(PPI)报告.xlsx", sheet_name='1')

macro_china_shrzgm_df = ak.macro_china_shrzgm()
macro_china_shrzgm_df.to_excel(excelPath+"社会融资规模增量统计.xlsx", sheet_name='1')

macro_china_new_house_price_df = ak.macro_china_new_house_price()
macro_china_new_house_price_df.to_excel(excelPath+"中国新房价指数.xlsx", sheet_name='1')

# macro_china_hb_df = None #ak.macro_china_hb()
# macro_china_hb_df.to_excel(excelPath+"中国币净投放与净回笼.xlsx", sheet_name='1')
#
# macro_china_gksccz_df = None #ak.macro_china_gksccz()
# macro_china_gksccz_df.to_excel(excelPath+"中国央行公开市场操作.xlsx", sheet_name='1')

macro_china_xfzxx_df = ak.macro_china_xfzxx()
macro_china_xfzxx_df.to_excel(excelPath+"中国消费者信心指数.xlsx", sheet_name='1')

macro_china_reserve_requirement_ratio_df = ak.macro_china_reserve_requirement_ratio()
macro_china_reserve_requirement_ratio_df.to_excel(excelPath+"中国存款准备金率.xlsx", sheet_name='1')

macro_china_freight_index_df = ak.macro_china_freight_index()
macro_china_freight_index_df.to_excel(excelPath+"中国航贸运价指数.xlsx", sheet_name='1')

macro_china_central_bank_balance_df = ak.macro_china_central_bank_balance()
macro_china_central_bank_balance_df.to_excel(excelPath+"中国央行货币当局资产负债.xlsx", sheet_name='1')
#
# macro_china_retail_price_index_df = ak.macro_china_retail_price_index()
# macro_china_retail_price_index_df.to_excel(excelPath+"中国商品零售价格指数.xlsx", sheet_name='1')
#
# macro_china_real_estate_df = ak.macro_china_real_estate()
# macro_china_real_estate_df.to_excel(excelPath+"中国国房景气指数.xlsx", sheet_name='1')
#
# macro_china_stock_market_cap_df = ak.macro_china_stock_market_cap()
# macro_china_stock_market_cap_df.to_excel(excelPath+"中国全国股票交易统计表.xlsx", sheet_name='1')
#
# macro_china_shibor_all_df = ak.macro_china_shibor_all()
# macro_china_shibor_all_df.to_excel(excelPath+"上海银行业同业拆借报告.xlsx", sheet_name='1')
#
# macro_china_hk_market_info_df = ak.macro_china_hk_market_info()
# macro_china_hk_market_info_df.to_excel(excelPath+"人民币香港银行同业拆息.xlsx", sheet_name='1')
#
# macro_china_daily_energy_df = ak.macro_china_daily_energy()
# macro_china_daily_energy_df.to_excel(excelPath+"中国日度沿海六大电库存.xlsx", sheet_name='1')
#
# macro_china_au_report_df = ak.macro_china_au_report()
# macro_china_au_report_df.to_excel(excelPath+"上海黄金交易所报告.xlsx", sheet_name='1')
#
# macro_china_ctci_detail_hist_df = ak.macro_china_ctci_detail_hist(year="2018")
# macro_china_ctci_detail_hist_df.to_excel(excelPath+"中国历史电煤价格指数.xlsx", sheet_name='1')
#
# macro_usa_lmci_se = ak.macro_usa_lmci()
# macro_usa_lmci_se.to_excel(excelPath+"美国LMCI.xlsx", sheet_name='1')
#
# macro_usa_cftc_nc_holding_df = ak.macro_usa_cftc_nc_holding()
# macro_usa_cftc_nc_holding_df.to_excel(excelPath+"美国商品期货交易委员会外汇类非商业持仓报告.xlsx", sheet_name='1')
#
# macro_usa_cftc_c_holding_df = ak.macro_usa_cftc_c_holding()
# macro_usa_cftc_c_holding_df.to_excel(excelPath+"美国商品期货交易委员会商品类非商业持仓报告.xlsx", sheet_name='1')
#
# macro_usa_cftc_merchant_currency_holding_df = ak.macro_usa_cftc_merchant_currency_holding()
# macro_usa_cftc_merchant_currency_holding_df.to_excel(excelPath+"美国商品期货交易委员会外汇类商业持仓报告.xlsx", sheet_name='1')
#
# macro_usa_cftc_merchant_goods_holding_df = ak.macro_usa_cftc_merchant_goods_holding()
# macro_usa_cftc_merchant_goods_holding_df.to_excel(excelPath+"美国商品期货交易委员会商品类商业持仓报告.xlsx", sheet_name='1')
#
# macro_cons_gold_volume_se = ak.macro_cons_gold_volume()
# macro_cons_gold_volume_se.to_excel(excelPath+"全球最大黄金ETF—SPDR Gold Trust持仓报告-总库存.xlsx", sheet_name='1')
#
# macro_cons_gold_change_se = ak.macro_cons_gold_change()
# macro_cons_gold_change_se.to_excel(excelPath+"全球最大黄金ETF—SPDR Gold Trust持仓报告-增持-减持.xlsx", sheet_name='1')
#
# macro_cons_gold_amount_se = ak.macro_cons_gold_amount()
# macro_cons_gold_amount_se.to_excel(excelPath+"全球最大黄金ETF—SPDR Gold Trust持仓报告-总价值-美元.xlsx", sheet_name='1')
#
# macro_cons_silver_volume_se = ak.macro_cons_silver_volume()
# macro_cons_silver_volume_se.to_excel(excelPath+"全球最大白银ETF–iShares Silver Trust持仓报告-总库存.xlsx", sheet_name='1')
#
# macro_cons_silver_change_se = ak.macro_cons_silver_change()
# macro_cons_silver_change_se.to_excel(excelPath+"全球最大白银ETF–iShares Silver Trust持仓报告-增持-减持.xlsx", sheet_name='1')
#
# macro_cons_silver_amount_se = ak.macro_cons_silver_amount()
# macro_cons_silver_amount_se.to_excel(excelPath+"全球最大白银ETF–iShares Silver Trust持仓报告-总价值.xlsx", sheet_name='1')


