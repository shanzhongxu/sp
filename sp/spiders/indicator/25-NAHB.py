import akshare as ak
import pandas as pd
macro_usa_nahb_house_market_index = ak.macro_usa_nahb_house_market_index()


with pd.ExcelWriter('/Users/shanzhongxu/Downloads/macro_usa_nahb_house_market_index.xlsx') as writer:
    macro_usa_nahb_house_market_index.to_excel(writer, sheet_name='1')
