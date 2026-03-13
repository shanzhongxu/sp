from cryptography.hazmat.primitives.ciphers import algorithms, Cipher, modes
from cryptography.hazmat.primitives.ciphers.algorithms import TripleDES
from cryptography.hazmat.backends import default_backend
import os

# 生成两个独立的密钥（每个密钥8字节）
key1 = os.urandom(8)
key2 = os.urandom(8)
print("Key2:", key1)
print("Key2:", key2)

# 为TDES-2KEY合并这两个密钥（第三个密钥与第一个密钥相同）
key1_upper = key1.hex().upper()
key2_upper = key2.hex().upper()
tdes_key_upper = (key1 + key2 + key1).hex().upper()

# 打印密钥（已经是HEX格式的字符串，直接打印即可）
print("Key1 (HEX):", key1_upper)
print("Key2 (HEX):", key2_upper)
print("TDES-2KEY (HEX):", tdes_key_upper)

# 将十六进制字符串转换为bytes
tdes_key_bytes = bytes.fromhex(tdes_key_upper)

# 打印转换后的bytes类型的TDES-2KEY
print("TDES-2KEY (BYTES):", tdes_key_bytes)
