import akshare as ak
import pandas as pd

# 获取数据
macro_china_lpr_df = ak.macro_china_lpr()
macro_bank_usa_interest_rate_df = ak.macro_bank_usa_interest_rate()

# 设置Excel文件路径
excel_filename = '/Users/shanzhongxu/Downloads/lpr.xlsx'

# 使用ExcelWriter来写入数据到不同的sheet中，而不会相互覆盖
with pd.ExcelWriter(excel_filename) as writer:
    macro_china_lpr_df.to_excel(writer, sheet_name='china')
    macro_bank_usa_interest_rate_df.to_excel(writer, sheet_name='usa')