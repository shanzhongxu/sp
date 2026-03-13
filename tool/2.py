import os
from cryptography import x509
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.x509.oid import NameOID
from cryptography.hazmat.backends import default_backend
from datetime import datetime, timedelta, timezone
import base64Tool

# 创建保存证书和密钥的目录
directory = "/Users/shanzhongxu/Downloads/s4/ca/3/"
os.makedirs(directory, exist_ok=True)

# Generate root key and certificate
root_key = rsa.generate_private_key(public_exponent=65537, key_size=4096, backend=default_backend())
root_subject = x509.Name([
    x509.NameAttribute(NameOID.COUNTRY_NAME, "US"),
    x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "California"),
    x509.NameAttribute(NameOID.LOCALITY_NAME, "San Francisco"),
    x509.NameAttribute(NameOID.ORGANIZATION_NAME, "MyCompany"),
    x509.NameAttribute(NameOID.COMMON_NAME, "root.mycompany.com"),
])
not_before = datetime.now(timezone.utc)
not_after = datetime.now(timezone.utc) + timedelta(days=3650)  # 10 years

root_cert = x509.CertificateBuilder().subject_name(root_subject).issuer_name(root_subject).public_key(
    root_key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(not_before).not_valid_after(
    not_after).add_extension(
    x509.BasicConstraints(ca=True, path_length=None), critical=True).sign(root_key, hashes.SHA256(), default_backend())
# Save the private key and root certificate
root_key_path = os.path.join(directory, "root_key.pem")
root_cert_path = os.path.join(directory, "root_cert.pem")
with open(root_key_path, "wb") as f:
    f.write(root_key.private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()))
with open(root_cert_path, "wb") as f:
    f.write(root_cert.public_bytes(serialization.Encoding.PEM))

# Encode the public certificate in base64
with open(root_cert_path, "rb") as f:
    root_cert_pem = f.read()
root_cert_b64 = base64.b64encode(root_cert_pem).decode('utf-8')

# Generate AWS CLI command
aws_cli_command = f"aws payment-cryptography import-key --key-material '{{\"RootCertificatePublicKey\":{{\"KeyAttributes\":{{\"KeyAlgorithm\":\"RSA_4096\",\"KeyClass\":\"PUBLIC_KEY\",\"KeyModesOfUse\":{{\"Verify\": true}},\"KeyUsage\":\"TR31_S0_ASYMMETRIC_KEY_FOR_DIGITAL_SIGNATURE\"}},\"PublicKeyCertificate\":\"{root_cert_b64}\"}}}}'"
print(aws_cli_command)
