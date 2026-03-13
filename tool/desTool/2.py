from XOR import xor_bytes, xor_hex

# # 1) 直接操作 bytes
# data = b"Hello"
# key = b"\x01\x02\x03"
# enc = xor_bytes(data, key)
# dec = xor_bytes(enc, key)   # 再异或一次就解密
# print(dec)                  # b'Hello'
#
# # 2) 用 HEX 字符串
# enc_hex = xor_hex("00112233", "A1B2C3")
# print(enc_hex)
# dec_hex = xor_hex(enc_hex, "A1B2C3")  # 再异或一次解回去
# print(dec_hex)
dec_hex = xor_hex("0000188120380400", "05554DDEDFC7FBFF")  # 再异或一次解回去
print(dec_hex)


