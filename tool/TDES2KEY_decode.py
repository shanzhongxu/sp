from Crypto.Cipher import DES3
from Crypto.Util.Padding import unpad
import binascii

# 假设的加密KeyMaterial（需要你提供实际的加密数据）
encrypted_key_material = b'加密数据的二进制表示'

# 密钥原文，已经是十六进制表示的密钥
key_hex = '8C878B5CF962AAE8242FEDDEBC112B9B'

# 将十六进制密钥转换为二进制
key = binascii.unhexlify(key_hex)

# 假设的初始化向量IV（如果使用了CBC模式）
iv = b'你的初始化向量'

# 创建一个TDES解密器
cipher = DES3.new(key, DES3.MODE_CBC, iv)

# 解密并去除填充
decrypted_key_material = unpad(cipher.decrypt(encrypted_key_material), DES3.block_size)

print("解密的KeyMaterial:", decrypted_key_material)
