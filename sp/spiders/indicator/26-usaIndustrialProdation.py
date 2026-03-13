import akshare as ak
import pandas as pd
macro_usa_industrial_production = ak.macro_usa_industrial_production()


with pd.ExcelWriter('/Users/shanzhongxu/Downloads/macro_usa_industrial_production.xlsx') as writer:
    macro_usa_industrial_production.to_excel(writer, sheet_name='1')
