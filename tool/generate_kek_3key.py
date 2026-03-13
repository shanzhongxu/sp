from Crypto.Random import get_random_bytes
from Crypto.Cipher import DES3

# 生成24字节的随机密钥 (TDES_3KEY 需要24字节)
def generate_tdes_3key():
    while True:
        key = get_random_bytes(24)
        try:
            # 检查密钥是否是一个有效的3DES密钥
            DES3.adjust_key_parity(key)
            break
        except ValueError:
            continue
    return key

# 生成并输出TDES_3KEY
tdes_3key = generate_tdes_3key()
print(f'TDES 3KEY: {tdes_3key.hex()}')
