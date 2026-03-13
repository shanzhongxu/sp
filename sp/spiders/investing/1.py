import inspect
import script_file as script_file  # 假设2.py文件名为script_file
import time
from datetime import  datetime

def main(exclude_functions=None):
    if exclude_functions is None:
        exclude_functions = []

    # 获取script_file中所有的函数
    all_functions = inspect.getmembers(script_file, inspect.isfunction)

    for name, func in all_functions:
        # 执行除了排除列表之外的所有无参函数
        if name not in exclude_functions:
            print(f"{datetime.now()}---Executing->{name}...")
            func()

if __name__ == '__main__':
    main(exclude_functions=["scrape_to_excel_with_click"])
    #
    # all_functions = inspect.getmembers(script_file, inspect.isfunction)
    # print(len(all_functions))