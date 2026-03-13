import akshare as ak
excelPath = "/Users/shanzhongxu/Downloads/data/";
# macro_china_retail_price_index_df = ak.macro_china_retail_price_index()
# macro_china_retail_price_index_df.to_excel(excelPath+"中国商品零售价格指数.xlsx", sheet_name='1')

macro_china_real_estate_df = ak.macro_china_real_estate()
macro_china_real_estate_df.to_excel(excelPath+"中国国房景气指数.xlsx", sheet_name='1')

macro_china_stock_market_cap_df = ak.macro_china_stock_market_cap()
macro_china_stock_market_cap_df.to_excel(excelPath+"中国全国股票交易统计表.xlsx", sheet_name='1')

macro_china_shibor_all_df = ak.macro_china_shibor_all()
macro_china_shibor_all_df.to_excel(excelPath+"上海银行业同业拆借报告.xlsx", sheet_name='1')

macro_china_hk_market_info_df = ak.macro_china_hk_market_info()
macro_china_hk_market_info_df.to_excel(excelPath+"人民币香港银行同业拆息.xlsx", sheet_name='1')

macro_china_daily_energy_df = ak.macro_china_daily_energy()
macro_china_daily_energy_df.to_excel(excelPath+"中国日度沿海六大电库存.xlsx", sheet_name='1')

macro_china_au_report_df = ak.macro_china_au_report()
macro_china_au_report_df.to_excel(excelPath+"上海黄金交易所报告.xlsx", sheet_name='1')

# macro_china_ctci_detail_hist_df = ak.macro_china_ctci_detail_hist(year="2018")
# macro_china_ctci_detail_hist_df.to_excel(excelPath+"中国历史电煤价格指数.xlsx", sheet_name='1')

macro_usa_lmci_se = ak.macro_usa_lmci()
macro_usa_lmci_se.to_excel(excelPath+"美国LMCI.xlsx", sheet_name='1')

macro_usa_cftc_nc_holding_df = ak.macro_usa_cftc_nc_holding()
macro_usa_cftc_nc_holding_df.to_excel(excelPath+"美国商品期货交易委员会外汇类非商业持仓报告.xlsx", sheet_name='1')

macro_usa_cftc_c_holding_df = ak.macro_usa_cftc_c_holding()
macro_usa_cftc_c_holding_df.to_excel(excelPath+"美国商品期货交易委员会商品类非商业持仓报告.xlsx", sheet_name='1')

macro_usa_cftc_merchant_currency_holding_df = ak.macro_usa_cftc_merchant_currency_holding()
macro_usa_cftc_merchant_currency_holding_df.to_excel(excelPath+"美国商品期货交易委员会外汇类商业持仓报告.xlsx", sheet_name='1')

macro_usa_cftc_merchant_goods_holding_df = ak.macro_usa_cftc_merchant_goods_holding()
macro_usa_cftc_merchant_goods_holding_df.to_excel(excelPath+"美国商品期货交易委员会商品类商业持仓报告.xlsx", sheet_name='1')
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
#

