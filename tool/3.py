from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
import binascii
import base64Tool

leaf_key_path = "/Users/shanzhongxu/Downloads/s4/ca/3/leaf_key.pem"
hex_string = "30E547A63764A48E109D4E16D9D9B3DA62527E9863D270B3807941BF38C8FC64FBBD1F2FD7A1AEDFB7B335A3F773063B1BF0080D532BD3CEA85AF3676AE3A39EA774322F9022FF9E3DD5AF904308743BA1462AA2D345CE568AB8A2ACE9014AC0979D34D84FEC4C1E79B7C51F06CF8B9396987290EE68CE3D3D8EAF3D086B20A06657B3539AC4307F0C2A375E18E29721D4E8E6ECF08DEB25363C5514D766DBE60EA3D38E23A36BA91711ABF5F3409ED437A36DE34B5162730D014D1D13398819246AF37B958B42DCF1749E5AB1DFC422DB29B86A8F2342A0D5C9FC2C3573A5993C18B6B2DEF1C401B8A129299DAD2C61343CDDCE730524B00E36248EE6D9143C"  # 示例：Hello

# 加载叶子证书的私钥
with open(leaf_key_path, "rb") as key_file:
    leaf_private_key = serialization.load_pem_private_key(
        key_file.read(),
        password=b"myverystrongpassword",  # 如果私钥有密码，这里需要填写密码
        backend=default_backend()
    )

# 假设你有一个 base64 编码的加密数据
# encrypted_data_base64 = ""
# encrypted_data = base64.b64decode(encrypted_data_base64)

encrypted_data = bytes.fromhex(hex_string)

# 使用私钥解密数据
try:
    decrypted_data = leaf_private_key.decrypt(
        encrypted_data,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    print("解密的数据:", decrypted_data.hex().upper())
    print("对比数据据: 4C2D87E6BB16988C0843FD9FA0700887",)
except Exception as e:
    print("解密失败:", str(e))
