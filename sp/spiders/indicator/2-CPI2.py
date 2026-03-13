import akshare as ak
import openpyxl
import pandas as pd


macro_china_cpi_yearly_df = ak.macro_china_cpi_yearly()
print(macro_china_cpi_yearly_df)

if isinstance(macro_china_cpi_yearly_df, pd.DataFrame):
    print(macro_china_cpi_yearly_df.columns)
elif isinstance(macro_china_cpi_yearly_df, pd.Series):
    print(macro_china_cpi_yearly_df.head())


# 创建工作簿和工作表
workbook = openpyxl.Workbook()
sheet = workbook.active

# 写入中国CPI数据
sheet.title = '中国CPI年率'
sheet['A1'] = '序号'
sheet['B1'] = '日期'
sheet['C1'] = '指数-年率'

if isinstance(macro_china_cpi_yearly_df, pd.DataFrame):
    for rowIndex, row in enumerate(macro_china_cpi_yearly_df.itertuples(), start=2):
        sheet.cell(row=rowIndex, column=1, value=row.Index)
        sheet.cell(row=rowIndex, column=2, value=getattr(row, 'date'))  # 假设DataFrame中的CPI列名为'CPI'
        sheet.cell(row=rowIndex, column=3, value=getattr(row, 'value'))  # 假设DataFrame中的CPI列名为'CPI'
elif isinstance(macro_china_cpi_yearly_df, pd.Series):
    for rowIndex, (index, value) in enumerate(macro_china_cpi_yearly_df.items(), start=2):
        sheet.cell(row=rowIndex, column=1, value=index)
        sheet.cell(row=rowIndex, column=2, value=value)
        sheet.cell(row=rowIndex, column=3, value=value)

# 保存文件
file_path = '/Users/shanzhongxu/Downloads/CPI-year.xlsx'  # 设定文件路径
workbook.save(file_path)  # 保存工作簿
