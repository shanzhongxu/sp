import binascii

# 输入的字符串（非十六进制数据）
input_data = "B36998900076186^TRACKONEONLY/DINERS^231200012312300"

# 将字符串转换为字节数据，使用UTF-8编码
data = input_data.encode('utf-8')

# 目标块大小为16字节（加密算法要求数据长度必须是16的倍数）
block_size = 16

# 计算需要填充的字节数，确保数据长度是16字节的倍数
padding_needed = block_size - (len(data) % block_size)

# 如果数据长度不是16的倍数，则进行零填充
if padding_needed > 0:
    padded_data = data + b'\x00' * padding_needed
else:
    padded_data = data  # 如果数据长度已是16的倍数，不需要填充

# 将填充后的数据转换为十六进制字符串
padded_hex_data = binascii.hexlify(padded_data).decode()

# 输出填充后的十六进制数据
print("填充后的十六进制数据: ", padded_hex_data)

# 打印填充后的字节长度，验证数据长度是否为16的倍数
print("填充后的字节长度: ", len(padded_data))
