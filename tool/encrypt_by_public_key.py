from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend
import os
import binascii

# 1. 生成随机密钥并格式化为十六进制字符串
random_key = os.urandom(16)  # 生成16字节的随机密钥
print(f"random_key key: {random_key}")
hex_key = binascii.hexlify(random_key).upper().decode('utf-8')  # 转换为大写的十六进制字符串
print(f"Plaintext key: {hex_key}")

hex_key = "3140A9C661B9FC59C6C5F3A4B84C3CC6"
print(f"Plaintext key: {hex_key}")

public_path="/Users/shanzhongxu/Downloads/s4/ca/public_key_1.pem"
public_path2="/Users/shanzhongxu/Downloads/s4/ca/publickey_2.pem"
# 2. 加载公钥
with open(public_path2, "rb") as key_file:
    public_key = serialization.load_pem_public_key(key_file.read(), backend=default_backend())

# 3. 使用公钥加密明文密钥
encrypted_key = public_key.encrypt(
    random_key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# 4. 将加密后的密钥转换为十六进制表示
wrapped_key_cryptogram = binascii.hexlify(encrypted_key).upper().decode('utf-8')

# 打印加密后的密钥
print(f"WrappedKeyCryptogram: {wrapped_key_cryptogram}")
