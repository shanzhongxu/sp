import requests
from tqdm import tqdm  # tqdm是一个快速、可扩展的Python进度条库

def download_pdf_with_progress(url, filename):
    response = requests.get(url, stream=True)

    # 获取文件总大小
    total_size = int(response.headers.get('content-length', 0))
    block_size = 1024  # 1 Kibibyte

    t = tqdm(total=total_size, unit='iB', unit_scale=True)

    with open(filename, 'wb') as file:
        for data in response.iter_content(block_size):
            t.update(len(data))
            file.write(data)
    t.close()

    if total_size != 0 and t.n != total_size:
        print("ERROR, something went wrong")
    else:
        print(f"Downloaded '{filename}' successfully.")

# 示例使用
pdf_url = 'https://city.boolan.com/ML-Summit2023-BJ.pdf'  # 替换为你想要下载的PDF的URL
save_path = '/Users/shanzhongxu/Downloads/ML-Summit2023-BJ.pdf'  # 替换为你想要保存PDF的路径

download_pdf_with_progress(pdf_url, save_path)
