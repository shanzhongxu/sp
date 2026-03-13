import akshare as ak
excelPath = "/Users/shanzhongxu/Downloads/";
macro_china_retail_price_index_df = ak.macro_china_retail_price_index()
macro_china_retail_price_index_df.to_excel(excelPath+"中国商品零售价格指数.xlsx", sheet_name='1')
