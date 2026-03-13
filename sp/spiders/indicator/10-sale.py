import akshare as ak
macro_china_consumer_goods_retail_df = ak.macro_china_consumer_goods_retail()
print(macro_china_consumer_goods_retail_df)

import akshare as ak
macro_usa_retail_sales_se = ak.macro_usa_retail_sales()
print(macro_usa_retail_sales_se.name)
print(macro_usa_retail_sales_se)



import openpyxl
# 创建工作簿和工作表
workbook = openpyxl.Workbook()
sheet = workbook.active

# 写入表头
sheet.title = '中国社会消费品零售额'
sheet['A1'] = '日期'
sheet['B1'] = '亿元'
rowIndex = 0
for index, row in macro_china_consumer_goods_retail_df.items():
    sheet.cell(row=rowIndex + 2, column=1, value=row['月份'])
    sheet.cell(row=rowIndex + 2, column=2, value=row['当月'])
    rowIndex+=1

sheet2 = workbook.create_sheet(title="美国零售销售月率")
sheet2['A1'] = '日期'
sheet2['B1'] = '%'
rowIndex2 = 0
for index, row in macro_usa_retail_sales_se.items():
    sheet2.cell(row=rowIndex2 + 2, column=1, value=index)
    sheet2.cell(row=rowIndex2 + 2, column=2, value=row)
    rowIndex2+=1

# 保存文件
workbook.save('/Users/shanzhongxu/Downloads/sale.xlsx')