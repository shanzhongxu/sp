import akshare as ak
macro_china_industrial_production_yoy_df = ak.macro_china_industrial_production_yoy()
print(macro_china_industrial_production_yoy_df)
print(macro_china_industrial_production_yoy_df.name)


import akshare as ak
macro_usa_industrial_production_se = ak.macro_usa_industrial_production()
print(macro_usa_industrial_production_se.name)
print(macro_usa_industrial_production_se)



import openpyxl
# 创建工作簿和工作表
workbook = openpyxl.Workbook()
sheet = workbook.active

# 写入表头
sheet.title = '中国规模以上工业增加值年率'
sheet['A1'] = '日期'
sheet['B1'] = '%'
rowIndex = 0
for index, row in macro_china_industrial_production_yoy_df.iteritems():
    sheet.cell(row=rowIndex + 2, column=1, value=index)
    sheet.cell(row=rowIndex + 2, column=2, value=row)
    rowIndex+=1

sheet2 = workbook.create_sheet(title="美国工业产出月率")
sheet2['A1'] = '日期'
sheet2['B1'] = '%'
rowIndex2 = 0
for index, row in macro_usa_industrial_production_se.iteritems():
    sheet2.cell(row=rowIndex2 + 2, column=1, value=index)
    sheet2.cell(row=rowIndex2 + 2, column=2, value=row)
    rowIndex2+=1

# 保存文件
workbook.save('/Users/shanzhongxu/Downloads/indeustrialProduction.xlsx')