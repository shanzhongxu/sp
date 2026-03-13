import akshare as ak
macro_usa_non_farm_se = ak.macro_usa_non_farm()
print(macro_usa_non_farm_se.name)
print(macro_usa_non_farm_se)

import openpyxl

# 创建工作簿和工作表
workbook = openpyxl.Workbook()
sheet = workbook.active

# 写入表头
sheet.title = '美国非农就业人数'
sheet['A1'] = '日期'
sheet['B1'] = '万人'
rowIndex = 0
for index, row in macro_usa_non_farm_se.items():
    sheet.cell(row=rowIndex + 2, column=1, value=index)
    sheet.cell(row=rowIndex + 2, column=2, value=row)
    rowIndex+=1

# 保存文件
workbook.save('/Users/shanzhongxu/Downloads/usaNonFarm.xlsx')