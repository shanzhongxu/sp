import akshare as ak
macro_bank_usa_interest_rate_se = ak.macro_bank_usa_interest_rate()
print('usa-rate')
print(macro_bank_usa_interest_rate_se)


macro_bank_china_interest_rate_se = ak.macro_bank_china_interest_rate()
print('china-rate')
print(macro_bank_china_interest_rate_se)


import openpyxl
# 创建工作簿和工作表
workbook = openpyxl.Workbook()
sheet = workbook.active

# 写入表头
sheet.title = '中国利率'
sheet['A1'] = '日期'
sheet['B1'] = '%'
rowIndex = 0
for index, row in macro_bank_china_interest_rate_se.iterrows():
    sheet.cell(row=rowIndex + 2, column=1, value=row['日期'])
    sheet.cell(row=rowIndex + 2, column=2, value=row['今值'])
    rowIndex+=1

sheet2 = workbook.create_sheet(title="美国利率")
sheet2['A1'] = '日期'
sheet2['B1'] = '%'
rowIndex2 = 0
for index, row in macro_bank_usa_interest_rate_se.iterrows():
    sheet2.cell(row=rowIndex2 + 2, column=1, value=row['日期'])
    sheet2.cell(row=rowIndex2 + 2, column=2, value=row['今值'])
    rowIndex2+=1

# 保存文件
workbook.save('/Users/shanzhongxu/Downloads/rate.xlsx')