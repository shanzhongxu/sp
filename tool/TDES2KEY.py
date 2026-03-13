from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import os

def hex_key_to_bytes(hex_key):
    return bytes.fromhex(hex_key)

def tdes_2key_encrypt(key, plaintext):
    # 将十六进制密钥转换为字节
    key_bytes = hex_key_to_bytes(key)
    # 2-Key TDES，复制前16字节形成24字节密钥
    key_bytes = key_bytes + key_bytes[:8]
    backend = default_backend()
    cipher = Cipher(algorithms.TripleDES(key_bytes), modes.CBC(os.urandom(8)), backend=backend)
    padder = padding.PKCS7(algorithms.TripleDES.block_size).padder()
    padded_data = padder.update(plaintext) + padder.finalize()
    encryptor = cipher.encryptor()
    encrypted_text = encryptor.update(padded_data) + encryptor.finalize()
    return encrypted_text.hex(), cipher.algorithm.block_size / 8, cipher.mode.initialization_vector.hex()

def tdes_2key_decrypt(key, hex_iv, hex_ciphertext):
    # 将十六进制密钥转换为字节
    key_bytes = hex_key_to_bytes(key)
    # 2-Key TDES，复制前16字节形成24字节密钥
    key_bytes = key_bytes + key_bytes[:8]
    # 将十六进制 IV 和 ciphertext 转换为字节
    iv = bytes.fromhex(hex_iv)
    ciphertext = bytes.fromhex(hex_ciphertext)
    backend = default_backend()
    cipher = Cipher(algorithms.TripleDES(key_bytes), modes.CBC(iv), backend=backend)
    decryptor = cipher.decryptor()
    decrypted_padded_text = decryptor.update(ciphertext) + decryptor.finalize()
    unpadder = padding.PKCS7(algorithms.TripleDES.block_size).unpadder()
    decrypted_text = unpadder.update(decrypted_padded_text) + unpadder.finalize()
    return decrypted_text.decode()

# 示例
key = '79ADAEF3212AADCE312ACE422ACCFEFB'
plaintext = b"Hello, this is a test message!"

# 加密
encrypted_hex, block_size, iv_hex = tdes_2key_encrypt(key, plaintext)
print("Encrypted (Hex):", encrypted_hex)
print("IV (Hex):", iv_hex)

# 解密
decrypted_text = tdes_2key_decrypt(key, iv_hex, encrypted_hex)
print("Decrypted:", decrypted_text)
