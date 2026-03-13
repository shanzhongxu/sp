import akshare as ak
import pandas as pd
macro_usa_nfib_small_business = ak.macro_usa_nfib_small_business()


with pd.ExcelWriter('/Users/shanzhongxu/Downloads/macro_usa_nfib_small_business.xlsx') as writer:
    macro_usa_nfib_small_business.to_excel(writer, sheet_name='1')
