import xml.etree.ElementTree as ET
import pandas as pd
from datetime import datetime

# 加载并解析XML文件
tree = ET.parse('/Users/shanzhongxu/Downloads/aigc567/1.xml')
root = tree.getroot()

# 定义一个安全查找文本的函数
def find_text(element, path, namespaces=None):
    node = element.find(path, namespaces=namespaces)
    return node.text if node is not None else ''

# 定义一个函数来解析并格式化日期
def format_date(date_str):
    if date_str:
        date_obj = datetime.strptime(date_str, "%a, %d %b %Y %H:%M:%S %z")
        return date_obj.strftime("%Y-%m-%d %H:%M:%S")
    return ''

# 初始化存储数据的字典
data = {
    '标题': [],
    '链接': [],
    '一句话描述（简介）': [],
    'LOGO，标志': [],
    'aout': [],
    'aprice': [],
    '网址分类目录': [],
    '网址标签': [],
    '发布于': [],
    '正文': []
}

# 遍历XML中的相关元素
for item in root.findall('.//item', namespaces={'wp': 'http://wordpress.org/export/1.2/'}):
    title = find_text(item, 'title')
    link = find_text(item, './wp:postmeta[wp:meta_key="_sites_link"]/wp:meta_value', namespaces={'wp': 'http://wordpress.org/export/1.2/'})
    description = find_text(item, './wp:postmeta[wp:meta_key="_sites_sescribe"]/wp:meta_value', namespaces={'wp': 'http://wordpress.org/export/1.2/'})
    logo = find_text(item, './wp:postmeta[wp:meta_key="_thumbnail"]/wp:meta_value', namespaces={'wp': 'http://wordpress.org/export/1.2/'})
    aout = find_text(item, './wp:postmeta[wp:meta_key="aout"]/wp:meta_value', namespaces={'wp': 'http://wordpress.org/export/1.2/'})
    aprice = find_text(item, './wp:postmeta[wp:meta_key="aprice"]/wp:meta_value', namespaces={'wp': 'http://wordpress.org/export/1.2/'})
    categories = ', '.join([cat.text for cat in item.findall('category[@domain="favorites"]')])
    tags = ', '.join([cat.text for cat in item.findall('category[@domain="sitetag"]')])
    pub_date_raw = find_text(item, 'pubDate')
    pub_date = format_date(pub_date_raw)  # 转换日期格式
    content = find_text(item, 'content:encoded', namespaces={'content': 'http://purl.org/rss/1.0/modules/content/'})

    # 添加到数据字典
    data['标题'].append(title)
    data['链接'].append(link)
    data['一句话描述（简介）'].append(description)
    data['LOGO，标志'].append(logo)
    data['aout'].append(aout)
    data['aprice'].append(aprice)
    data['网址分类目录'].append(categories)
    data['网址标签'].append(tags)
    data['发布于'].append(pub_date)
    data['正文'].append(content)

# 将数据字典转换为DataFrame
df = pd.DataFrame(data)

# 保存到Excel文件
df.to_excel('/Users/shanzhongxu/Downloads/aigc567/output.xlsx', index=False)
