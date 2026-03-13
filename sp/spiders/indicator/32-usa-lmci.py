import akshare as ak
excelPath = "/Users/shanzhongxu/Downloads/";

macro_usa_lmci_se = ak.macro_usa_lmci()
macro_usa_lmci_se.to_excel(excelPath+"美国LMCI.xlsx", sheet_name='1')
