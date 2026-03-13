import akshare as ak
macro_china_trade_balance_df = ak.macro_china_trade_balance()
print(macro_china_trade_balance_df)
print(macro_china_trade_balance_df.name)


macro_usa_trade_balance_se = ak.macro_usa_trade_balance()
print(macro_usa_trade_balance_se.name)
print(macro_usa_trade_balance_se)


import openpyxl
# 创建工作簿和工作表
workbook = openpyxl.Workbook()
sheet = workbook.active

# 写入表头
sheet.title = '中国贸易差额'
sheet['A1'] = '日期'
sheet['B1'] = '亿美元'
rowIndex = 0
for index, row in macro_china_trade_balance_df.items():
    sheet.cell(row=rowIndex + 2, column=1, value=index)
    sheet.cell(row=rowIndex + 2, column=2, value=row)
    rowIndex+=1

sheet2 = workbook.create_sheet(title="美国贸易差额")
sheet2['A1'] = '日期'
sheet2['B1'] = '亿美元'
rowIndex2 = 0
for index, row in macro_usa_trade_balance_se.items():
    sheet2.cell(row=rowIndex2 + 2, column=1, value=index)
    sheet2.cell(row=rowIndex2 + 2, column=2, value=row)
    rowIndex2+=1

# 保存文件
workbook.save('/Users/shanzhongxu/Downloads/trade.xlsx')