import akshare as ak
import openpyxl

# macro_china_gdp_yearly_df = ak.macro_china_gdp_yearly()
# print(macro_china_gdp_yearly_df)

macro_usa_gdp_monthly_se = ak.macro_usa_gdp_monthly()

# 创建工作簿和工作表
workbook = openpyxl.Workbook()
sheet = workbook.active
#
# # 写入表头
# sheet.title = '中国GDP年率'
# sheet['A1'] = '日期'
# sheet['B1'] = 'GDP（年率）'
#
# # 写入数据
# for index, row in macro_china_gdp_yearly_df.iterrows():
#     sheet.cell(row=index + 2, column=1, value=row['date'])
#     sheet.cell(row=index + 2, column=2, value=row['value'])

# sheet2 = workbook.create_sheet(title="美国GDP年率")  # 创建工作表并设置名称
# sheet2['A1'] = '日期'
# sheet2['B1'] = 'GDP（年率）'

sheet.title = '美国GDP年率'
sheet['A1'] = '日期'
sheet['B1'] = 'GDP（年率）'

for index, row in macro_usa_gdp_monthly_se.iterrows():
    sheet.cell(row=index + 2, column=1, value=row['日期'])
    sheet.cell(row=index + 2, column=2, value=row['今值'])

# 保存文件
workbook.save('/Users/shanzhongxu/Downloads/GDP.xlsx')

