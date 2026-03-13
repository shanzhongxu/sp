def recover_xor_component(target_key: str, known_component: str) -> str:
    """
    已知目标密钥和其中一个异或分量，还原出另一个分量
    原理：若 A XOR B = C（C是目标密钥），则 B = C XOR A，A = C XOR B

    Args:
        target_key: 32位16进制字符串（目标密钥，即两个分量异或的结果）
        known_component: 32位16进制字符串（已知的其中一个分量）

    Returns:
        32位大写16进制字符串（还原出的另一个分量）

    Raises:
        ValueError: 输入不是32位16进制字符串时抛出
    """
    # 验证输入长度
    if len(target_key) != 32 or len(known_component) != 32:
        raise ValueError("目标密钥和已知分量都必须是32位16进制字符串")

    try:
        # 转换为整数
        target_int = int(target_key, 16)
        known_int = int(known_component, 16)

        # 核心：异或可逆运算，计算另一个分量
        recovered_int = target_int ^ known_int

        # 转换为32位大写16进制字符串（补零）
        recovered_hex = format(recovered_int, '032X')

        return recovered_hex

    except ValueError as e:
        raise ValueError(f"输入不是有效的16进制字符串: {e}")


# 验证函数（确保还原结果正确）
def verify_xor_components(comp1: str, comp2: str, target_key: str) -> bool:
    """验证两个分量异或后是否等于目标密钥"""
    try:
        int1 = int(comp1, 16)
        int2 = int(comp2, 16)
        result = format(int1 ^ int2, '032X')
        return result == target_key.upper()
    except:
        return False


# 测试示例
if __name__ == "__main__":
    # 已知条件
    target_key = "05554DDEDFC7FBFF"  # 目标密钥
    known_comp1 = "0000188120380400"  # 已知分量1

    try:
        # 还原分量2
        recovered_comp2 = recover_xor_component(target_key, known_comp1)
        print(f"目标密钥:       {target_key}")
        print(f"已知分量1:      {known_comp1}")
        print(f"还原出的分量2:  {recovered_comp2}")

        # 验证：分量1 + 还原的分量2 异或是否等于目标密钥
        is_correct = verify_xor_components(known_comp1, recovered_comp2, target_key)
        print(f"还原结果是否正确: {is_correct}")

        # 反向验证：用目标密钥 + 还原的分量2 还原分量1
        recovered_comp1 = recover_xor_component(target_key, recovered_comp2)
        print(f"反向还原的分量1:  {recovered_comp1}")
        print(f"反向还原是否一致: {recovered_comp1 == known_comp1}")

    except ValueError as e:
        print(f"错误: {e}")