import pandas as pd
import openpyxl
import akshare as ak

# 获取数据
macro_china_cpi_monthly_df = ak.macro_china_cpi_monthly()
print(macro_china_cpi_monthly_df)
if isinstance(macro_china_cpi_monthly_df, pd.DataFrame):
    print(macro_china_cpi_monthly_df.columns)
elif isinstance(macro_china_cpi_monthly_df, pd.Series):
    print(macro_china_cpi_monthly_df.head())

macro_usa_cpi_monthly_se = ak.macro_usa_cpi_monthly()
print(macro_usa_cpi_monthly_se)
if isinstance(macro_usa_cpi_monthly_se, pd.DataFrame):
    print(macro_usa_cpi_monthly_se.columns)
elif isinstance(macro_usa_cpi_monthly_se, pd.Series):
    print(macro_usa_cpi_monthly_se.head())

# 创建工作簿和工作表
workbook = openpyxl.Workbook()
sheet = workbook.active

# 写入中国CPI数据
sheet.title = '中国CPI指数'
sheet['A1'] = '日期'
sheet['B1'] = '指数'

if isinstance(macro_china_cpi_monthly_df, pd.DataFrame):
    for rowIndex, row in enumerate(macro_china_cpi_monthly_df.itertuples(), start=2):
        sheet.cell(row=rowIndex, column=1, value=row.Index)
        sheet.cell(row=rowIndex, column=2, value=getattr(row, 'CPI'))  # 假设DataFrame中的CPI列名为'CPI'
elif isinstance(macro_china_cpi_monthly_df, pd.Series):
    for rowIndex, (index, value) in enumerate(macro_china_cpi_monthly_df.items(), start=2):
        sheet.cell(row=rowIndex, column=1, value=index)
        sheet.cell(row=rowIndex, column=2, value=value)

# 创建并写入美国CPI数据
sheet2 = workbook.create_sheet(title="美国CPI指数")
sheet2['A1'] = '日期'
sheet2['B1'] = '指数'

if isinstance(macro_usa_cpi_monthly_se, pd.Series):
    for rowIndex, (index, value) in enumerate(macro_usa_cpi_monthly_se.items(), start=2):
        sheet2.cell(row=rowIndex, column=1, value=index)
        sheet2.cell(row=rowIndex, column=2, value=value)
elif isinstance(macro_usa_cpi_monthly_se, pd.DataFrame):
    for rowIndex, row in enumerate(macro_usa_cpi_monthly_se.itertuples(), start=2):
        sheet2.cell(row=rowIndex, column=1, value=row.Index)
        sheet2.cell(row=rowIndex, column=2, value=getattr(row, 'CPI'))  # 同样假设DataFrame中的CPI列名为'CPI'

# 保存文件
file_path = '/Users/shanzhongxu/Downloads/CPI.xlsx'  # 设定文件路径
workbook.save(file_path)  # 保存工作簿
