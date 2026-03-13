def xor_hex_keys(hex_str1: str, hex_str2: str) -> str:
    """
    将两个32位的16进制字符串进行异或运算，生成新的32位16进制密钥

    Args:
        hex_str1: 第一个32位16进制字符串
        hex_str2: 第二个32位16进制字符串

    Returns:
        32位的异或结果16进制字符串（小写）

    Raises:
        ValueError: 输入不是32位16进制字符串时抛出
    """
    # 验证输入长度
    if len(hex_str1) != 32 or len(hex_str2) != 32:
        raise ValueError("输入的16进制字符串必须是32位长度")

    try:
        # 将16进制字符串转换为整数
        int1 = int(hex_str1, 16)
        int2 = int(hex_str2, 16)

        # 执行异或运算
        xor_result = int1 ^ int2

        # 将结果转换回32位16进制字符串（补零，小写，去掉0x前缀）
        # format格式说明：032x 表示补零到32位，x表示小写16进制
        hex_result = format(xor_result, '032X')

        return hex_result

    except ValueError as e:
        raise ValueError(f"输入不是有效的16进制字符串: {e}")


# 测试示例
if __name__ == "__main__":
    # 测试用的两个32位16进制字符串
    key1 = "11111111111111111111111111111111"
    key2 = "33333333333333333333333333333333"

    try:
        # 生成异或密钥
        new_key = xor_hex_keys(key1, key2)
        print(f"原始密钥1: {key1}")
        print(f"原始密钥2: {key2}")
        print(f"异或后的密钥: {new_key}")

        # 验证结果长度（确保是32位）
        print(f"新密钥长度: {len(new_key)}")

    except ValueError as e:
        print(f"错误: {e}")