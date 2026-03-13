import akshare as ak
import pandas as pd


macro_china_gdzctz = ak.macro_china_gdzctz()
with pd.ExcelWriter('/Users/shanzhongxu/Downloads/macro_china_gdzctz.xlsx') as writer:
    macro_china_gdzctz.to_excel(writer, sheet_name='macro_china_gdzctz')

