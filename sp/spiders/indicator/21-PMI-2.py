import akshare as ak
import requests
import pandas as pd
import time
import json

import akshare as ak

macro_usa_pmi_se = ak.macro_usa_pmi()
print(macro_usa_pmi_se)


macro_usa_ism_pmi_se = ak.macro_usa_ism_pmi()
print(macro_usa_ism_pmi_se)



with pd.ExcelWriter('/Users/shanzhongxu/Downloads/uas_pmi_data.xlsx') as writer:
    macro_usa_pmi_se.to_excel(writer, sheet_name='USA PMI')
    macro_usa_ism_pmi_se.to_excel(writer, sheet_name='USA ISM PMI')