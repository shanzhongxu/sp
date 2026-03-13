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

#使用openssl 命令将cer文件转换成pem文件
# openssl x509 -inform der -in "PAX OCA DEV01.cer" -out "paxrocadev01.pem"
# openssl x509 -inform der -in "PAX RCA R01.cer" -out "paxrcar01.pem"


directory = "/Users/shanzhongxu/Downloads/NPT_RSA_WRAP_Cert/"
# root_cert_path = os.path.join(directory, "paxrcar01.pem")
# root_cert_path = os.path.join(directory, "paxrocadev01.pem")
root_cert_path = os.path.join(directory, "NPT_RKMS_Wrap_Cert.pem")


# Encode the public certificate in base64
with open(root_cert_path, "rb") as f:
    root_cert_pem = f.read()
root_cert_b64 = base64.b64encode(root_cert_pem).decode('utf-8')


print(root_cert_pem)
print(root_cert_b64)
# Generate AWS CLI command
aws_cli_command = f"aws payment-cryptography import-key --key-material '{{\"RootCertificatePublicKey\":{{\"KeyAttributes\":{{\"KeyAlgorithm\":\"RSA_4096\",\"KeyClass\":\"PUBLIC_KEY\",\"KeyModesOfUse\":{{\"Verify\": true}},\"KeyUsage\":\"TR31_S0_ASYMMETRIC_KEY_FOR_DIGITAL_SIGNATURE\"}},\"PublicKeyCertificate\":\"{root_cert_b64}\"}}}}'"
print(aws_cli_command)