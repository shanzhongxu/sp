import akshare as ak
macro_usa_ppi_se = ak.macro_usa_ppi()
print(macro_usa_ppi_se.name)
print(macro_usa_ppi_se)


macro_china_ppi_yearly_df = ak.macro_china_ppi_yearly()
print(macro_china_ppi_yearly_df.name)
print(macro_china_ppi_yearly_df)


import openpyxl
# 创建工作簿和工作表
workbook = openpyxl.Workbook()
sheet = workbook.active

# 写入表头
sheet.title = '中国PPI指数'
sheet['A1'] = '日期'
sheet['B1'] = '指数'
rowIndex = 0
for index, row in macro_china_ppi_yearly_df.items():
    sheet.cell(row=rowIndex + 2, column=1, value=index)
    sheet.cell(row=rowIndex + 2, column=2, value=row)
    rowIndex+=1

sheet2 = workbook.create_sheet(title="美国PPI指数")
sheet2['A1'] = '日期'
sheet2['B1'] = '指数'
rowIndex2 = 0
for index, row in macro_usa_ppi_se.items():
    sheet2.cell(row=rowIndex2 + 2, column=1, value=index)
    sheet2.cell(row=rowIndex2 + 2, column=2, value=row)
    rowIndex2+=1

# 保存文件
workbook.save('/Users/shanzhongxu/Downloads/PPI.xlsx')