from Crypto.Cipher import DES3
from Crypto.Random import get_random_bytes
import base64

# 2KEY TDES 密钥长度：16 字节（128 位）
KEY_SIZE = 16
# 分组大小：8 字节（64 位）
BLOCK_SIZE = DES3.block_size

def generate_key() -> bytes:
    """生成随机 16 字节密钥"""
    return get_random_bytes(KEY_SIZE)

def generate_iv() -> bytes:
    """生成随机 8 字节初始化向量"""
    return get_random_bytes(BLOCK_SIZE)

def encrypt(plaintext: bytes, key: bytes, iv: bytes) -> bytes:
    """
    使用 2KEY TDES-CBC 加密
    :param plaintext: 明文（字节串）
    :param key: 16 字节密钥
    :param iv: 8 字节初始化向量
    :return: 密文（字节串）
    """
    # 创建密码器对象，使用 CBC 模式
    cipher = DES3.new(key, DES3.MODE_CBC, iv)
    # 执行加密（自动应用 PKCS7 填充）
    ciphertext = cipher.encrypt(plaintext)
    return ciphertext

def decrypt(ciphertext: bytes, key: bytes, iv: bytes) -> bytes:
    """
    使用 2KEY TDES-CBC 解密
    :param ciphertext: 密文（字节串）
    :param key: 16 字节密钥
    :param iv: 8 字节初始化向量
    :return: 明文（字节串）
    """
    cipher = DES3.new(key, DES3.MODE_CBC, iv)
    # 执行解密（自动去除 PKCS7 填充）
    plaintext = cipher.decrypt(ciphertext)
    return plaintext

if __name__ == "__main__":
    # 1. 生成随机密钥和 IV
    key = generate_key()
    iv = generate_iv()

    print("密钥 (Base64):", base64.b64encode(key).decode())
    print("IV   (Base64):", base64.b64encode(iv).decode())

    # 2. 待加密的明文
    plaintext_str = "Hello, 2KEY TDES! 这是 Python 版本的测试。"
    plaintext_bytes = plaintext_str.encode("utf-8")
    print("\n明文:", plaintext_str)

    # 3. 加密
    ciphertext_bytes = encrypt(plaintext_bytes, key, iv)
    print("密文 (Base64):", base64.b64encode(ciphertext_bytes).decode())

    # 4. 解密
    decrypted_bytes = decrypt(ciphertext_bytes, key, iv)
    decrypted_str = decrypted_bytes.decode("utf-8")
    print("解密后明文:", decrypted_str)