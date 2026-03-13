import akshare as ak
import pandas as pd
macro_usa_ism_non_pmi_se = ak.macro_usa_ism_non_pmi()


with pd.ExcelWriter('/Users/shanzhongxu/Downloads/macro_usa_ism_non_pmi.xlsx') as writer:
    macro_usa_ism_non_pmi_se.to_excel(writer, sheet_name='macro_usa_ism_non_pmi PMI')
