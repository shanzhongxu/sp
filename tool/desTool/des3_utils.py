#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from Crypto.Cipher import DES3
from Crypto.Util.Padding import pad, unpad


def hex_to_bytes(s: str) -> bytes:
    """HEX 字符串 -> bytes（允许中间有空格）"""
    s = s.replace(" ", "")
    return bytes.fromhex(s)


def bytes_to_hex(b: bytes) -> str:
    """bytes -> HEX 字符串（大写）"""
    return b.hex().upper()


def build_key(key_hex: str) -> bytes:
    """
    构造 3DES 密钥（调整奇偶校验位）

    :param key_hex: 16 或 24 字节的 HEX 字符串（32 或 48 个十六进制字符）
    """
    key = hex_to_bytes(key_hex)
    if len(key) not in (16, 24):
        raise ValueError("3DES 密钥必须是 16 或 24 字节（即 32 或 48 位 hex）")
    return DES3.adjust_key_parity(key)


def _new_cipher(mode: str, key: bytes, iv_hex: str | None):
    """内部：根据模式创建 Cipher"""
    m = mode.upper()
    if m == "ECB":
        return DES3.new(key, DES3.MODE_ECB)
    elif m == "CBC":
        if not iv_hex:
            raise ValueError("CBC 模式必须提供 IV")
        iv = hex_to_bytes(iv_hex)
        if len(iv) != 8:
            raise ValueError("IV 必须是 8 字节（16 位 hex）")
        return DES3.new(key, DES3.MODE_CBC, iv)
    else:
        raise ValueError("不支持的模式，只支持 ECB / CBC")


def encrypt_3des(
    mode: str,
    key_hex: str,
    data_hex: str,
    iv_hex: str | None = None,
    use_padding: bool = True,
) -> str:
    """
    3DES 加密，HEX 输入 / HEX 输出

    :param mode:        "ECB" 或 "CBC"
    :param key_hex:     密钥 HEX
    :param data_hex:    明文 HEX
    :param iv_hex:      CBC 模式的 IV HEX（8 字节 = 16 个 hex 字符）
    :param use_padding: True=使用 PKCS7 填充；False=不填充（数据长度必须是 8 的倍数）
    :return:            密文 HEX（大写）
    """
    key = build_key(key_hex)
    data = hex_to_bytes(data_hex)

    if use_padding:
        data = pad(data, 8)

    cipher = _new_cipher(mode, key, iv_hex)
    ct = cipher.encrypt(data)
    return bytes_to_hex(ct)


def decrypt_3des(
    mode: str,
    key_hex: str,
    data_hex: str,
    iv_hex: str | None = None,
    use_padding: bool = True,
) -> str:
    """
    3DES 解密，HEX 输入 / HEX 输出

    :param mode:        "ECB" 或 "CBC"
    :param key_hex:     密钥 HEX
    :param data_hex:    密文 HEX
    :param iv_hex:      CBC 模式的 IV HEX
    :param use_padding: True=按 PKCS7 去填充；False=不做 unpad
    :return:            明文 HEX（大写）
    """
    key = build_key(key_hex)
    ct = hex_to_bytes(data_hex)

    cipher = _new_cipher(mode, key, iv_hex)
    pt = cipher.decrypt(ct)

    if use_padding:
        pt = unpad(pt, 8)

    return bytes_to_hex(pt)


# ===================== 示例 main =====================

if __name__ == "__main__":
    # 示例 1：CBC + PKCS7 填充
    print("=== 示例 1：CBC + PKCS7 ===")
    key_hex1 = "0123456789ABCDEFFEDCBA9876543210"
    iv_hex1 = "0001020304050607"
    data_hex1 = "00112233445566778899AABBCCDDEEFF"

    cipher_hex1 = encrypt_3des("CBC", key_hex1, data_hex1, iv_hex1, use_padding=True)
    print("CBC cipher =", cipher_hex1)

    plain_hex1 = decrypt_3des("CBC", key_hex1, cipher_hex1, iv_hex1, use_padding=True)
    print("CBC plain  =", plain_hex1)

    # 示例 2：ECB + NoPadding（你现在遇到的这种场景）
    print("\n=== 示例 2：ECB + NoPadding ===")
    key_hex2 = "673D5DB57580F4BCA279515843B5A779"
    data_hex2 = "C8A65D6002EE240C"  # 8 字节密文，对应 NoPadding 的明文

    # 解密（不做 padding）
    plain_hex2 = decrypt_3des("ECB", key_hex2, data_hex2, use_padding=False)
    print("ECB plain  =", plain_hex2)

    # 如果你有明文 HEX，需要按 NoPadding 加密，也用 use_padding=False：
    # cipher_hex2 = encrypt_3des("ECB", key_hex2, plain_hex2, use_padding=False)
    # print("ECB cipher =", cipher_hex2)