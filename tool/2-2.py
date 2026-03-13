import base64Tool
from cryptography import x509
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.x509.oid import NameOID
from cryptography.hazmat.backends import default_backend
from datetime import datetime, timedelta

root_key_path = "/Users/shanzhongxu/Downloads/s4/ca/3/root_key.pem"
root_cert_path = "/Users/shanzhongxu/Downloads/s4/ca/3/root_cert.pem"
leaf_key_path ="/Users/shanzhongxu/Downloads/s4/ca/3/leaf_key.pem"
leaf_cert_path ="/Users/shanzhongxu/Downloads/s4/ca/3/leaf_cert.pem"
# 读取根密钥
with open(root_key_path, "rb") as key_file:
    root_key = serialization.load_pem_private_key(
        key_file.read(),
        password=None,
        backend=default_backend()
    )

# 读取根证书
with open(root_cert_path, "rb") as cert_file:
    root_cert = x509.load_pem_x509_certificate(
        cert_file.read(),
        default_backend()
    )

# 生成叶子证书的密钥
leaf_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
    backend=default_backend()
)

# 创建叶子证书的信息
leaf_subject = x509.Name([
    x509.NameAttribute(NameOID.COUNTRY_NAME, u"US"),
    x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, u"California"),
    x509.NameAttribute(NameOID.LOCALITY_NAME, u"San Francisco"),
    x509.NameAttribute(NameOID.ORGANIZATION_NAME, u"MyApp"),
    x509.NameAttribute(NameOID.COMMON_NAME, u"myapp.com"),
])

# 签发叶子证书
leaf_cert = x509.CertificateBuilder().subject_name(
    leaf_subject
).issuer_name(
    root_cert.subject
).public_key(
    leaf_key.public_key()
).serial_number(
    x509.random_serial_number()
).not_valid_before(
    datetime.utcnow()
).not_valid_after(
    datetime.utcnow() + timedelta(days=365)  # 1 year
).add_extension(
    x509.BasicConstraints(ca=False, path_length=None), critical=True
).sign(
    private_key=root_key,
    algorithm=hashes.SHA256(),
    backend=default_backend()
)

with open(leaf_key_path, "wb") as key_file:
    key_file.write(
        leaf_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.BestAvailableEncryption(b"myverystrongpassword")  # 使用密码保护私钥
        )
    )

# 将叶子证书保存到文件
with open(leaf_cert_path, "wb") as cert_file:
    cert_file.write(leaf_cert.public_bytes(serialization.Encoding.PEM))



# 将叶子证书转换为 base64 编码
encoded_leaf_cert = base64.b64encode(leaf_cert.public_bytes(serialization.Encoding.PEM)).decode('utf-8')

# 构建 JSON 结构
json_structure = {
    "ExportKeyIdentifier": "arn:aws:payment-cryptography:us-east-2:111122223333:key/tqv5yij6wtxx64pi",
    "KeyMaterial": {
        "KeyCryptogram": {
            "CertificateAuthorityPublicKeyIdentifier": "arn:aws:payment-cryptography:eu-central-1:222634372059:key/wwvcrzo5bned4fsx",
            "WrappingKeyCertificate": encoded_leaf_cert,
            "WrappingSpec": "RSA_OAEP_SHA_256"
        }
    }
}

# 输出 JSON 结构
import json
print("echo '"+json.dumps(json_structure+"' | tee export-key.json", indent=4))
