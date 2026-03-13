#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def xor_bytes(data: bytes, key: bytes) -> bytes:
    """
    对字节数组做异或（加/解密都是这个函数）
    :param data: 原始数据 bytes
    :param key:  密钥 bytes（会循环使用）
    :return:     异或后的 bytes
    """
    if not key:
        raise ValueError("key 不能为空")

    out = bytearray(len(data))
    klen = len(key)
    for i, b in enumerate(data):
        out[i] = b ^ key[i % klen]
    return bytes(out)


def xor_hex(data_hex: str, key_hex: str) -> str:
    """
    对 HEX 字符串做异或，返回 HEX 字符串
    :param data_hex: 原始数据 HEX，如 '00112233'
    :param key_hex:  密钥 HEX，如 'A1B2C3'
    :return:         结果 HEX（大写）
    """
    data = bytes.fromhex(data_hex.replace(" ", ""))
    key = bytes.fromhex(key_hex.replace(" ", ""))
    return xor_bytes(data, key).hex().upper()