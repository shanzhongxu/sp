import akshare as ak
macro_china_fx_reserves_yearly_df = ak.macro_china_foreign_exchange_gold()
print(macro_china_fx_reserves_yearly_df)

# 设置Excel文件路径
excel_filename = '/Users/shanzhongxu/Downloads/fx_reserves.xlsx'
macro_china_fx_reserves_yearly_df.to_excel(excel_filename, index=False)
