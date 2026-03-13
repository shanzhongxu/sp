import base64

def base64_encrypt(text: str) -> str:
    """
    对字符串进行Base64加密

    参数:
        text: 需要加密的字符串

    返回:
        加密后的Base64字符串

    异常:
        TypeError: 输入不是字符串时抛出
    """
    if not isinstance(text, str):
        raise TypeError("输入必须是字符串")

    # 将字符串编码为bytes，再进行Base64加密
    text_bytes = text.encode('utf-8')
    encrypted_bytes = base64.b64encode(text_bytes)
    return encrypted_bytes.decode('utf-8')


def base64_decrypt(encrypted_text: str) -> str:
    """
    对Base64加密的字符串进行解密

    参数:
        encrypted_text: 需要解密的Base64字符串

    返回:
        解密后的原始字符串

    异常:
        TypeError: 输入不是字符串时抛出
        ValueError: 输入不是有效的Base64字符串时抛出
    """
    if not isinstance(encrypted_text, str):
        raise TypeError("输入必须是字符串")

    try:
        # 将Base64字符串解码为bytes，再转换为原始字符串
        encrypted_bytes = encrypted_text.encode('utf-8')
        decrypted_bytes = base64.b64decode(encrypted_bytes)
        return decrypted_bytes.decode('utf-8')
    except (base64.binascii.Error, UnicodeDecodeError) as e:
        raise ValueError("无效的Base64字符串，解密失败") from e


# 示例用法
if __name__ == "__main__":
    # 原始文本
    original_text = "admin:root123"
    print(f"原始文本: {original_text}")

    # 加密
    encrypted = base64_encrypt(original_text)
    print(f"加密后: {encrypted}")

    # 解密
    decrypted = base64_decrypt(encrypted)
    print(f"解密后: {decrypted}")

    # 验证加密解密是否一致
    print(f"加密解密是否一致: {original_text == decrypted}")
