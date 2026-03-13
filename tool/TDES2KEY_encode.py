from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from binascii import unhexlify, hexlify

# 密钥以十六进制字符串形式提供
key_hex = '8C878B5CF962AAE8242FEDDEBC112B9B'
key = unhexlify(key_hex)  # 将十六进制字符串转换为二进制数据

# 由于是 TDES 2-Key，我们将前8字节重复使用作为第三个密钥
key += key[:8]

# 初始化加密算法
algorithm = algorithms.TripleDES(key)
mode = modes.ECB()  # 这里使用 ECB 模式，可以根据需要更改为其他模式
cipher = Cipher(algorithm, mode, backend=default_backend())
encryptor = cipher.encryptor()

# 需要加密的明文数据
plain_key_hex = '8A8349794C9EE9A4C2927098F249FED6'
plaintext = unhexlify(plain_key_hex)  # 确保数据长度是8的倍数
ciphertext = encryptor.update(plaintext) + encryptor.finalize()

# 输出加密后的密文
print("Ciphertext (Hex):", hexlify(ciphertext).decode())
