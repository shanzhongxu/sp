
k1 = "B0096K0TB00E0000668654335400F66153CFB499C32058939EB28DC2128159A88CB854C709763AC54750C615A5BC1B74"
def hex_to_ascii(hex_str: str) -> str:
    """
    将十六进制字符串转换为ASCII字符串
    :param hex_str: 输入十六进制字符串（允许包含空格）
    :return: ASCII字符串或错误信息
    """
    # 移除所有空白字符和非十六进制字符
    cleaned_hex = ''.join(filter(str.isalnum, hex_str.strip().upper()))

    # 验证有效性
    if not cleaned_hex:
        return "错误：输入为空"
    if len(cleaned_hex) % 2 != 0:
        return "错误：十六进制长度必须为偶数"
    try:
        # 转换为字节后解码
        byte_data = bytes.fromhex(cleaned_hex)
        return byte_data.decode()
    except (ValueError, UnicodeDecodeError) as e:
        return f"转换错误：{str(e)}"
print(hex_to_ascii(k1))