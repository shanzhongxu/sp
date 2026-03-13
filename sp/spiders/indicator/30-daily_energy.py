import akshare as ak
excelPath = "/Users/shanzhongxu/Downloads/";

macro_china_daily_energy_df = ak.macro_china_daily_energy()
macro_china_daily_energy_df.to_excel(excelPath+"中国日度沿海六大电库存.xlsx", sheet_name='1')
