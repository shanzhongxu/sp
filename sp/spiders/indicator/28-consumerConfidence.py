import akshare as ak
import pandas as pd
macro_usa_cb_consumer_confidence = ak.macro_usa_cb_consumer_confidence()


with pd.ExcelWriter('/Users/shanzhongxu/Downloads/macro_usa_cb_consumer_confidence.xlsx') as writer:
    macro_usa_cb_consumer_confidence.to_excel(writer, sheet_name='1')
