import akshare as ak
import openpyxl

# Function to write data into a sheet
def write_data_to_sheet(sheet, data_df):
    sheet['A1'] = 'date'
    sheet['B1'] = 'open'
    sheet['C1'] = 'close'
    sheet['D1'] = 'high'
    sheet['E1'] = 'low'
    sheet['F1'] = 'amount'

    rowIndex = 0
    for index, row in data_df.iterrows():
        sheet.cell(row=rowIndex + 2, column=1, value=row['date'])
        sheet.cell(row=rowIndex + 2, column=2, value=row['open'])
        sheet.cell(row=rowIndex + 2, column=3, value=row['close'])
        sheet.cell(row=rowIndex + 2, column=4, value=row['high'])
        sheet.cell(row=rowIndex + 2, column=5, value=row['low'])
        sheet.cell(row=rowIndex + 2, column=6, value=row['volume'])
        rowIndex += 1

# Get stock data
sh000001_stock_zh_index_daily_df = ak.stock_zh_index_daily(symbol="sh000001")
sz399001_stock_zh_index_daily_df = ak.stock_zh_index_daily(symbol="sz399001")
sh000002_stock_zh_index_daily_df = ak.stock_zh_index_daily(symbol="sh000002")
dji_stock_us_daily_df = ak.stock_us_daily(symbol=".DJI", adjust="")
inx_stock_us_daily_df = ak.stock_us_daily(symbol=".INX", adjust="")
ixic_stock_us_daily_df = ak.stock_us_daily(symbol=".IXIC", adjust="")



# Create a workbook and sheets
workbook = openpyxl.Workbook()
sheet1 = workbook.active
sheet1.title = '上证'

sheet2 = workbook.create_sheet(title="深证成指")
sheet3 = workbook.create_sheet(title="上证A股")
sheet4 = workbook.create_sheet(title="道琼斯")
sheet5 = workbook.create_sheet(title="标普500指数")
sheet6 = workbook.create_sheet(title="纳斯达克")

# Write data to sheets
write_data_to_sheet(sheet1, sh000001_stock_zh_index_daily_df)
write_data_to_sheet(sheet2, sz399001_stock_zh_index_daily_df)
write_data_to_sheet(sheet3, sh000002_stock_zh_index_daily_df)
write_data_to_sheet(sheet4, dji_stock_us_daily_df)
write_data_to_sheet(sheet5, inx_stock_us_daily_df)
write_data_to_sheet(sheet6, ixic_stock_us_daily_df)

# Save the workbook
workbook.save('/Users/shanzhongxu/Downloads/data/stock.xlsx')
