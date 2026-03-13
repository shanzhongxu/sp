import os
from cryptography import x509
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.x509.oid import NameOID
from cryptography.hazmat.backends import default_backend
from datetime import datetime, timedelta, timezone
import base64

# 读取证书 生成导入aws 命令


import base64
from cryptography import x509
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization

def extract_public_key_from_certificate(cert_path):
    """从PEM格式证书中提取公钥并转换为Base64编码"""
    try:
        # 读取证书文件
        with open(cert_path, 'rb') as f:
            cert_data = f.read()

        # 加载证书
        cert = x509.load_pem_x509_certificate(cert_data, default_backend())

        # 获取公钥
        public_key = cert.public_key()
        print(public_key)
        # 将公钥序列化为PEM格式
        public_key_pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

        # 移除PEM格式的头部和尾部标记，只保留Base64编码部分
        pem_lines = public_key_pem.decode('utf-8').strip()
        print(pem_lines)
        base64Data = base64.b64encode(public_key_pem).decode('utf-8')
        # base64_data = ''.join(pem_lines[1:-1])  # 跳过-----BEGIN PUBLIC KEY-----和-----END PUBLIC KEY-----

        return base64Data
    except Exception as e:
        print(f"Error: {e}")
        return None


if __name__ == "__main__":
    # 证书文件路径
    certificate_path = "/Users/shanzhongxu/Downloads/ruibai/rootCA-public.pem"
    # certificate_path = "/Users/shanzhongxu/Downloads/ruibai/cert.pem"

    # 提取并转换公钥
    public_key_base64 = extract_public_key_from_certificate(certificate_path)

    print(public_key_base64)
    # Generate AWS CLI command
    aws_cli_command = f"aws payment-cryptography import-key --key-material '{{\"RootCertificatePublicKey\":{{\"KeyAttributes\":{{\"KeyAlgorithm\":\"RSA_2048\",\"KeyClass\":\"PUBLIC_KEY\",\"KeyModesOfUse\":{{\"Verify\": true}},\"KeyUsage\":\"TR31_S0_ASYMMETRIC_KEY_FOR_DIGITAL_SIGNATURE\"}},\"PublicKeyCertificate\":\"{public_key_base64}\"}}}}'"
    print(aws_cli_command)