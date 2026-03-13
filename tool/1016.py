def pad_hex_data_to_multiple_of_16(data):
    # 将字符串转换为字节
    data_bytes = data.encode('utf-8')

    # 将字节数据转换为16进制字符串
    hex_data = data_bytes.hex().upper()
    print("hex_data : ",hex_data)
    # 计算需要补充的字符数，使长度为16的倍数
    remainder = len(hex_data) % 16
    padding_length = (16 - remainder) if remainder != 0 else 0

    # 在16进制字符串后补充相应数量的'0'字符
    padded_hex_data = hex_data + '0' * padding_length

    return padded_hex_data


# 原始数据
data = 'B36998900076186^TRACKONEONLY/DINERS^231200012312300'
# 获取处理后的16进制数据
padded_hex_data = pad_hex_data_to_multiple_of_16(data)

# 输出结果
print("处理前的数据",data)
print("处理后的16进制数据：", padded_hex_data)
print("处理后的16进制长度：", len(padded_hex_data))
print("补充后长度是否为16的倍数：", len(padded_hex_data) % 16 == 0)
