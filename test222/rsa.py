from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.backends import default_backend
import base64


def rsa_encrypt_with_pubkey(public_key_b64, plaintext):
    """
    使用Base64编码的PKCS#8 RSA公钥加密明文
    :param public_key_b64: Base64编码的RSA公钥（即你提供的字符串）
    :param plaintext: 待加密的明文（字符串）
    :return: Base64编码的加密结果（方便存储和传输）
    """
    try:
        # 步骤1：将Base64编码的公钥解码为字节数据
        public_key_bytes = base64.b64decode(public_key_b64)

        # 步骤2：加载PKCS#8格式的RSA公钥（X.509标准）
        # serialization.load_pem_public_key 适用于PEM格式（带-----BEGIN PUBLIC KEY-----）
        # serialization.load_der_public_key 适用于DER格式（此处Base64解码后为DER格式）
        public_key = serialization.load_der_public_key(
            data=public_key_bytes,
            backend=default_backend()
        )

        # 步骤3：将明文转换为字节流（指定编码，推荐utf-8）
        plaintext_bytes = plaintext.encode("utf-8")

        # 步骤4：执行RSA加密（使用OAEP填充，更安全，优于PKCS1v15）
        # RSA加密有长度限制：加密数据长度 ≤ 公钥密钥长度/8 - 填充长度（OAEP填充通常占用42字节）
        encrypted_bytes = public_key.encrypt(
            plaintext_bytes,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),  # 掩码生成函数
                algorithm=hashes.SHA256(),  # 哈希算法
                label=None
            )
        )

        # 步骤5：将加密后的字节数据转换为Base64编码（方便传输和存储）
        encrypted_b64 = base64.b64encode(encrypted_bytes).decode("utf-8")

        return encrypted_b64

    except Exception as e:
        raise Exception(f"RSA加密失败：{str(e)}")


# 测试使用
if __name__ == "__main__":
    # 你的Base64编码RSA公钥
    target_public_key_b64 = "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAya7ilkrHkEmk0qNwBdK1ScihV2nq/6Yz/+Mz1X4U8vhumaJRUKamxsrXq86+0lcK/+e6psCBb04w1d+Yfm9n/mMXRvzXgUYKwhUZkuiTcteY4DgMTS4Gkm1GaIkGuEZXpuDQmF+mgAGCJh2xtK9o2imwBL5g18TqL4KZhlyqoTJrwI/7xqO046x6F5XOPqYD58HoZwqxjvc+gAHCV3sh9BMv9GbXvYGhIu8BS4CRU0HJ15BvVrcfZiSkR+z6SUNvRqKCjcvIv4pnk97IRguWSpFsqNGTeIfTgcedRCiIu3PNzv934J9IF9GWEAUzdwrRoNb7YWMC4YZqZwpXyWRtUQIDAQAB"

    # 待加密的明文
    need_encrypt_text = "335B886ED82092A4"

    # 执行加密
    encrypted_result = rsa_encrypt_with_pubkey(target_public_key_b64, need_encrypt_text)

    # 输出结果
    print("加密后的Base64结果：")
    print(encrypted_result)