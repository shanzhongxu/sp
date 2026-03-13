

import akshare as ak
import pandas as pd

# 获取宏观中国进出口数据
macro_china_reserve_requirement_ratio = ak.macro_china_reserve_requirement_ratio()
excel_filename = '/Users/shanzhongxu/Downloads/macro_china_reserve_requirement_ratio.xlsx'
macro_china_reserve_requirement_ratio.to_excel(excel_filename, index=False)

