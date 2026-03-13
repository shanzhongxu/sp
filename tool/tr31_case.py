from Crypto.Cipher import DES3
from Crypto.Random import get_random_bytes


def tdes_encrypt(key, data):
    # 为了适配 TDES 2-Key，我们需要重复第一个密钥
    tdes_key = key + key[:8]
    cipher = DES3.new(tdes_key, DES3.MODE_ECB)

    # PKCS7 Padding
    padding_length = 8 - len(data) % 8
    data += bytes([padding_length] * padding_length)

    encrypted_data = cipher.encrypt(data)
    return encrypted_data


def tdes_decrypt(key, encrypted_data):
    tdes_key = key + key[:8]
    cipher = DES3.new(tdes_key, DES3.MODE_ECB)

    data = cipher.decrypt(encrypted_data)

    # PKCS7 Padding Removal
    padding_length = data[-1]
    data = data[:-padding_length]

    return data


# 测试加密和解密
if __name__ == "__main__":
    # 随机生成一个16字节的密钥
    key = get_random_bytes(16)
    data = b"Hello, world!"

    encrypted = tdes_encrypt(key, data)
    print("Encrypted:", encrypted.hex())

    decrypted = tdes_decrypt(key, encrypted)
    print("Decrypted:", decrypted)
