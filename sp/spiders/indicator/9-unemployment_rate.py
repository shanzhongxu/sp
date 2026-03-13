import akshare as ak
macro_usa_unemployment_rate_se = ak.macro_usa_unemployment_rate()
print(macro_usa_unemployment_rate_se.name)
print(macro_usa_unemployment_rate_se)

import openpyxl
# 创建工作簿和工作表
workbook = openpyxl.Workbook()
sheet = workbook.active

# 写入表头
sheet.title = '中国失业率'
sheet['A1'] = '日期'
sheet['B1'] = '失业率'
rowIndex = 0
for index, row in macro_usa_unemployment_rate_se.iteritems():
    sheet.cell(row=rowIndex + 2, column=1, value=index)
    sheet.cell(row=rowIndex + 2, column=2, value=row)
    rowIndex+=1

# 保存文件
workbook.save('/Users/shanzhongxu/Downloads/unemployment.xlsx')