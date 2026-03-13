from Crypto.Cipher import DES3
from Crypto.Util.Padding import unpad
import binascii

# 密钥加密密钥 (KEK) 和 TR-31 封装的密钥材料
kek_hex = '8C878B5CF962AAE8242FEDDEBC112B9B'
key_material_hex = 'B0096B0TX00E00001EBF131426B8CAE6C7205A62F6CED62B58549BA5588AFBDF12F8E36268B345BE55A8BCF355932019'

# 将十六进制字符串转换为字节
kek = binascii.unhexlify(kek_hex)
key_material = binascii.unhexlify(key_material_hex)

# 设置解密参数，这里需要知道正确的IV和模式，假设使用的是CBC模式
iv = b'\x00' * 8  # 示例IV，实际使用时应从密钥封装中获取或者使用适当的值
cipher = DES3.new(kek, DES3.MODE_CBC, iv)

try:
    # 解密密钥材料
    decrypted_key = cipher.decrypt(key_material)
    # 尝试去填充解密后的数据，如果需要
    decrypted_key_unpadded = unpad(decrypted_key, DES3.block_size)
    print("解密后的密钥：", binascii.hexlify(decrypted_key_unpadded))
except ValueError as e:
    print("解密错误：", str(e))
