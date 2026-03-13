import akshare as ak
import pandas as pd

# 获取宏观中国进出口数据
macro_china_hgjck_df = ak.macro_china_hgjck()

# 将数据写入 Excel 文件
excel_filename = '/Users/shanzhongxu/Downloads/macro_china_hgjck_data.xlsx'
macro_china_hgjck_df.to_excel(excel_filename, index=False)

print(f'Data has been written to {excel_filename}')



