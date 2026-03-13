from Crypto.Cipher import DES3
from Crypto.Util.Padding import unpad

def hex_to_bytes(hex_str):
    return bytes.fromhex(hex_str)

def decrypt_tr31_key_block(encrypted_key, kek_hex):
    # 将KEK从16字节扩展到24字节用于TDES 2-Key
    kek = hex_to_bytes(kek_hex)
    tdes_key = kek + kek[:8]  # 创建24字节的TDES 2-Key

    # 初始化解密Cipher
    cipher = DES3.new(tdes_key, DES3.MODE_ECB)  # 使用ECB模式
    encrypted_key_bytes = hex_to_bytes(encrypted_key)
    decrypted_key = cipher.decrypt(encrypted_key_bytes)

    # 假设使用PKCS7填充，需要去除
    try:
        decrypted_key = unpad(decrypted_key, DES3.block_size)
    except ValueError:
        print("Padding is incorrect, or data corrupted")

    return decrypted_key.hex()

# 使用示例
if __name__ == "__main__":

    encrypted_key = "B0120B1TX00S0100KS1812345678901234560001CA9DF4EE1385BB8786C9C6D583FA485430AA90A4D870DAB6361FBF5A27C068EBEA628E1B2A69C1E4"
    kek = "8C878B5CF962AAE8242FEDDEBC112B9B"

    decrypted_key = decrypt_tr31_key_block(encrypted_key, kek)
    print("Decrypted Key:", decrypted_key)
