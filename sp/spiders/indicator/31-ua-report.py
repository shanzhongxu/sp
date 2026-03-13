import akshare as ak
excelPath = "/Users/shanzhongxu/Downloads/";

macro_china_au_report_df = ak.macro_china_au_report()
macro_china_au_report_df.to_excel(excelPath+"上海黄金交易所报告.xlsx", sheet_name='1')
