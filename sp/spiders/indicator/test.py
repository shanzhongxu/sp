import pandas as pd
import os
import openpyxl

# 设置文件夹路径
folder_path = '/Users/shanzhongxu/Downloads/data/'

# 使用 with 语句确保文件正确关闭
with pd.ExcelWriter('/Users/shanzhongxu/Downloads/merged_excel.xlsx', engine='openpyxl') as writer:
    # 遍历文件夹中的所有文件
    for filename in os.listdir(folder_path):
        if filename.endswith('.xlsx') or filename.endswith('.xls'):
            file_path = os.path.join(folder_path, filename)

            try:
                # 尝试使用 openpyxl 引擎读取 Excel 文件
                xls = pd.ExcelFile(file_path, engine='openpyxl')

                for sheet_name in xls.sheet_names:
                    # 读取每个工作表
                    df = pd.read_excel(file_path, sheet_name=sheet_name, engine='openpyxl')

                    # 创建新的工作表名称（文件名 + '_' + 工作表名），并确保长度不超过31字符
                    new_sheet_name = f"{os.path.splitext(filename)[0]}_{sheet_name}"[:31]

                    # 将数据写入新工作表
                    df.to_excel(writer, sheet_name=new_sheet_name, index=False)

            except Exception as e:
                # 打印错误信息并继续处理下一个文件
                print(f"Error reading file {filename}: {e}")
                continue
