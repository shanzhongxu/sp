import base64

import base64Tool
import re
from cryptography import x509
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.hashes import SHA256

# 示例数据
base64_wrapping_key_certificate_chain = """
LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUZ2VENDQTZXZ0F3SUJBZ0lSQU1yUVJIWTM0SnBuWFNqSVdWbG85WkF3RFFZSktvWklodmNOQVFFTkJRQXcKZ1lreEN6QUpCZ05WQkFZVEFsVlRNUmt3RndZRFZRUUtEQkJCVjFNZ1EzSjVjSFJ2WjNKaGNHaDVNU0V3SHdZRApWUVFMREJoQlYxTWdVR0Y1YldWdWRDQkRjbmx3ZEc5bmNtRndhSGt4RVRBUEJnTlZCQWdNQ0ZacGNtZHBibWxoCk1SVXdFd1lEVlFRRERBd3lNakkyTXpRek56SXdOVGt4RWpBUUJnTlZCQWNNQ1VGeWJHbHVaM1J2YmpBZUZ3MHkKTmpBeE1qY3dPRFUxTXpaYUZ3MHlOakF5TWpZd09UVTFNelphTUN3eEZUQVRCZ05WQkFNTURESXlNall6TkRNMwpNakExT1RFVE1CRUdBMVVFQlJNS05UUTJNRGcxTnpNME9UQ0NBaUl3RFFZSktvWklodmNOQVFFQkJRQURnZ0lQCkFEQ0NBZ29DZ2dJQkFKaSt2enNlZGxFYm81T3NlVHBIUWNxWmQ3bzNuZHNqTXA4VWV1NkxYa0Z4aHY0a0JMelIKMEczTCtzUGJzZnA3Z1F5anFmWWg3b2RIaGtyWUhQWGJkc3NqU1NKazgxTnpURzhuakNNOG44V21jbnFOUTQ5egpoUlFwa21OYll0Qm9aRzg1cjc2UVRGTkVHZG5jc2pxdVgvVXl1RmlrcTQrdEk4TU5qb0Q0YXMzbHpTcUw0UHBiCmxPOGdMMnpLMnYzMzBIQ3N4WkNaUjN2TnNTeSs5MzRLY1o4bGQyRDNvQTVuVmNoT0crdkRiYzFiODRFZlp4eE4KaXB3UURJSW5HcEhOdktXRTJyVFllMzNlaXdVNkg5RWNPTHVJRUNtV3QyeXlMdzBBckltandKM3pZYm02WlZpZwpEQXFPemtaemI1d3JKOVVRTFZiNXVseGlOeWpJWEp5b1V3azducjByTjBQQzZJZ1EvL3ZRUW1tV1hYZCtnb2JLCkhPYWlWTUFncmwzOEVvMzRjaDZQOHVBM285TUF3VU5VL2lUbUU5eDhKVG9FUDZkckNEeXlRRU5wL0hUc1pqR2oKSEFNMG4za3ptTTJuTWh3cFl0VFdZS29ENmZKcElCQ2dJQUtkREYyWmxOQTkrNmRzci9sVnQ3UktIRkoyRFQ5VgowUUdUS3dybXBtZmQxZzl3c1ZHSVJoRUsxTG5YaEhndW82dE1TTkdkOVoyek5ZZXA3bzF1YmpvNVFGUFlPdE1rCkVnQkxzUWtOVWVJZnZQKzAxTjlaNXdxM2NwZmd3KzRrblZrYUsxOHNpL09qM2Y0OWxXTlpONHZUR3hCa1B2UHMKQ0lML0V3dWYxT0NyaHNId2pXWmRGem5aUkEvZ2ZvN2hYaGRwREcrN25Mcy9qcnh0VFg2dFZzS3ZBZ01CQUFHagpmREI2TUFrR0ExVWRFd1FDTUFBd0h3WURWUjBqQkJnd0ZvQVVuajVjQ2JWRHJPOTFuOGJIZDd5WFBZcGJxZjB3CkhRWURWUjBPQkJZRUZMeEVLRzJMRkdyNGJ6Qkt2UmpSSUJhd2Zmd0VNQTRHQTFVZER3RUIvd1FFQXdJRm9EQWQKQmdOVkhTVUVGakFVQmdnckJnRUZCUWNEQVFZSUt3WUJCUVVIQXdJd0RRWUpLb1pJaHZjTkFRRU5CUUFEZ2dJQgpBRnhFVXd3NEFPbmpZUEtDRlMzVzBCSjQwSU5PcHJKQWpIdmt4akdnZnhoZ0lROVhCUzlYajVSZTByVVQ0S2s3CjZBb085Ymk5dWJvMGV4emlsZmtnWThtMmpJczBNdWZtZUNEbitLeTN0QjVVdDJzQnJiOWw3ZDIvZytEdlFFajQKZmF3a3dKaHJOVFF5QlRlR0N4MDV1Z2pRQnpyK3ZoN0d5U1gwNlhIUWlaWHZWYXlaRmFEVFVBN25rTitDalczMgpuZUFwTTUycDEzYXhrTHdFS1ljRnBKdytVZzVxSnBJYVhBNmlKSUFSSDl4VzlGTUVPNjdieE9zVXRYRnFwWGNGClFYQU1EeVlKVm9xbVR2Ulp5ZjM4WlZVejdEZFZYaHNGa1lIaHQ4ZFNJdXJ2cjRDWHlscmdtcjVyRlRtRU1YQVQKS3pJRUdYeEdDdlRmTkhWdzJ1VlV6ZjBPeldWVUQybGNzSTBlZDIrdzVXSVB6VWFIbHNDTTFpcGxKb2RKNVBidQpNWXRDM0RvSXBaL3BCWlZxNjBLdXllV094RzBlMmx5NkdBWnZ0bFdUMjN2dWtoMTE3MzNMRDgxSklZbEM2ZDl6Cjg2cFF4NHgvRVRjd0VNZ1pudWFXWEtqY0xaTk45NVoxcFlOQlpCWlNPVTN6S3NWT1NBSFlsYlRVUXN4Q1poNnIKV0trdEhzV1BzWVovT3NFRitJRTVucGsvTUR0MDFOb2xibkZWWS9tR1B6Q0sxakZXWStEcWtPenlvY005TWRyaApWMEpYeVBBNEdHWHFscjgwT2hEYTZWNFRST3JrUVA2UjFoRExQUE53SE9PaTlqK1BKMHM4U1BGWG4vdUpNV3MzCmxXcU5xTDJIL3BQSmhpQ08waGtkcWI0Yzc3SXo5Q0EzL0JCcFM1YWRTWllICi0tLS0tRU5EIENFUlRJRklDQVRFLS0tLS0=
"""

data_to_encrypt = bytes.fromhex("AAAAAAAAAAAAAAAA5555555555555555")
# base64_wrapping_key_certificate_chain = """
# LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUV2RENDQXFTZ0F3SUJBZ0lRUmpzRFpCODhlSDRKWFErSEk5YndlVEFOQmdrcWhraUc5dzBCQVEwRkFEQ0IKaVRFTE1Ba0dBMVVFQmhNQ1ZWTXhHVEFYQmdOVkJBb01FRUZYVXlCRGNubHdkRzluY21Gd2FIa3hJVEFmQmdOVgpCQXNNR0VGWFV5QlFZWGx0Wlc1MElFTnllWEIwYjJkeVlYQm9lVEVSTUE4R0ExVUVDQXdJVm1seVoybHVhV0V4CkZUQVRCZ05WQkFNTURESXlNall6TkRNM01qQTFPVEVTTUJBR0ExVUVCd3dKUVhKc2FXNW5kRzl1TUI0WERUSTEKTURreE1qQXlORFF6TlZvWERUSTFNVEF4TWpBek5EUXpOVm93TERFVk1CTUdBMVVFQXd3TU1qSXlOak0wTXpjeQpNRFU1TVJNd0VRWURWUVFGRXdvek5UUTVNVE0xT0RnMU1JSUJJakFOQmdrcWhraUc5dzBCQVFFRkFBT0NBUThBCk1JSUJDZ0tDQVFFQThjWVJCK3kxWFdKUml3d2lZNkJhMGRXM0c0OTc0amJXSHRvQVlGM0NSOXFXNms3TWNJYnUKN09kU2lBZmIwS0h6OXFVeVhSN3Iwb3BXU0tVeGk3TmtBeWVWYUFTL0x5UldBWWc3Z21ZWFVxaUpYV1JkV2FIKwoyakkvbysyMER0dS93dEZlU0Jmdno0Slh4d2tvMHJnMFpwdUVLcStsbU9jL2FhNThldUtSVXdueVM2ZG0yaXNyCmtuZGJudG9Ydm52OFEwVnNZcTNBUENwa0lXcFFGMDl5RkFMYi9tWmtwbC94c2R0dnZLSDFsYkJHeWFEaXhlOEwKeElNREhBakMvc0V4aEQrSy9SWG9TcFhWZk93aHVLNHVZRVc5MU40UlpiNE5NYzBLazFocU5RMkI5bHJPUDB1TApZTWh2YVVkYjQvMzdBNkticmNxWDFlT3RzR1RzUFZOR3FRSURBUUFCbzN3d2VqQUpCZ05WSFJNRUFqQUFNQjhHCkExVWRJd1FZTUJhQUZCb0ZRdENrTnpFNlBXZC9wamgwb2hick9pL2pNQjBHQTFVZERnUVdCQlNkcVFCeDBteDcKT3R6aXRseGNkbUpScHNrSlpEQU9CZ05WSFE4QkFmOEVCQU1DQmFBd0hRWURWUjBsQkJZd0ZBWUlLd1lCQlFVSApBd0VHQ0NzR0FRVUZCd01DTUEwR0NTcUdTSWIzRFFFQkRRVUFBNElDQVFBdkpydjdta3V6eDBGeFVua3VEdTIyCkZaeEUxQURpZjhvYTFlNnJkOU9URVJFSDRRQmUyanYrVjdkSGZ5MlZZUk9XNXRnT01FVXJKUFh1TmRSM3FHNEgKYU1mNXJsbFplejZjc3RZMmo0SnpQWlBZL1kvTmNDZHNkWkNNM0s5MWt3QmJobGJxWTFhZVZ2cG5tZjg2azNzNAoyVzE2dnBWUHJKakFOODkyc0QvTHZWeHBMNWRtU1JOTTcrYTR1OGJaT2ZBRUdEK0VGd0RYeElTTUJOcEF3Q3V1CkprMTVlUjlZWDdUS1RTWnhtclY3bFRnK2tid0Y2ZDg5dENvbEZ0UEpRTFZIaGlUdk5jZGZHKytrcEo0SitSTzAKZlArcTcwYlZ2K0J3TFpvajUvZkE4SjNQTWlsQm03aDRRU0swZTdjSDJVNWpsQW94blNBRGx0WWJDbm9sejAzdwpKclpGWEc1MW1DbFBoNStVWlRVK3dQZ0V4bXdyV2I2ZnU1YzJmSU1vdFkxeXNpNTFERVFkRkZoOW5vbUlaU25mClkzWFlRMktMZTQ5UE55VmNlZUU1cjFJUTFDVlpqdkRkZ215L01OeUY5L0grczZ3aWlLODFIUWdoYkp3eDAxTXQKdnB1aVl4bHhxdFpXbzc4L3hjTThhbkFEdjJNUy9zTUpRSitBOEttTnJzK1c5ZmI2R3FFSmlXMHA1WVRkTlo0VQprT2pFamtUSThPU3NxM095VU5rOXVHTVV6bEFxYWZIdUV4d0VQeWhSUS9PYitEVi9pVlc4T04yMlc5alUranJLClBxRmRmVnRmRHF1RTJVbUtDb1Zsc0xYV2d4TFdqZlJ2SjlwdmMrNDBMb3RnZ3c0V25Ic0dTK2lWb2Q4MVRNa3IKN2VHVEF5OHg4bTRHaE01dVIzOVZ2UT09Ci0tLS0tRU5EIENFUlRJRklDQVRFLS0tLS0=
# """
#
# data_to_encrypt = bytes.fromhex("67A78C388ADF616BEC405EE389C1BFA7")

# 1. 解码 Base64 证书链
def decode_certificate_chain(base64_certificate_chain):
    try:
        # 首先解码 Base64 数据
        decoded_data = base64.b64decode(base64_certificate_chain).decode("utf-8")
        # 使用正则表达式查找每个证书
        pem_certificates = re.findall(r"-----BEGIN CERTIFICATE-----.*?-----END CERTIFICATE-----", decoded_data, re.DOTALL)
        return pem_certificates
    except Exception as e:
        print(f"Error decoding certificate chain: {e}")
        return []

# 2. 解析 X.509 证书并提取公钥
def extract_public_key_from_certificate(pem_certificate):
    cert_obj = x509.load_pem_x509_certificate(pem_certificate.encode('utf-8'), default_backend())
    public_key = cert_obj.public_key()
    return public_key

# 3. 使用公钥加密数据
def encrypt_with_public_key(public_key, data):
    ciphertext = public_key.encrypt(
        data
        ,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=SHA256()),
            algorithm=SHA256(),
            label=None
        )
    )
    return ciphertext

def encrypt_with_public_key2(public_key, data):
    ciphertext = public_key.encrypt(
        data,
        padding.PKCS1v15()
    )
    return ciphertext

# 4. 解码证书链并尝试提取公钥
pem_certificates = decode_certificate_chain(base64_wrapping_key_certificate_chain)
print(pem_certificates)


if not pem_certificates:
    raise ValueError("No valid certificates found in the provided chain.")

# 5. 尝试从证书链中提取第一个公钥
public_key = None
for pem_certificate in pem_certificates:
    try:
        public_key = extract_public_key_from_certificate(pem_certificate)
        print("Public Key extracted successfully!")
        break
    except ValueError as e:
        print(f"Failed to extract public key from certificate: {e}")

public_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)
print(public_pem)
# public_pem = b'-----BEGIN PUBLIC KEY-----MIICIjANBgkqhkiG9w0BAQEFAAOCAg8AMIICCgKCAgEA7dRdAQ/MZhwcp6YSqbo8LKQb3MI6AsQ4b38poHkrhHO5+pcP9dXLfsXCJsS2gvrvDpOpfYsEdZQFbN5uQp937uHEfdbOBYHIXgFfv02+NUG718hc6IwqqXCvt4pg+F86F+TuLRf6WCL9fASXBXnDsHN0ufb7iDxYgEFfKutE+DB3gx1FcxTtM8zyV9Tygvk0MyFHixhExH1rbjmRqZL+B7vohyz0PrWneGGgIVp1vIh9w1pYHLI1z6qk0w1boDm8RcV09lLk79lcuaNUEQYihmm5lr98Iq3IyaxSL/cilmKUN6+5GLLC4c2HwNFo5tRxq7HrFunujWkVNDCGW1ZqYoW1ldPg89Rnmn9zMf+/od4QwktGH3PPtr6PkYqeG7ulQlAB6e7uJS0ly++BZsbzPZbsC7sFLbRs/G3LeGjV9xS/FMJMbA/WCTFwyZBuTAqNTlrCUJfZq+fBqItJvySlDSXHZKTPftRI1r/5ri0H0BGPEiR6CfkFT2Np/Zww7UAYRQX6xbQx7n4+UNwZy6qqFkredKWEREDeR7OKaLCKiyauIk44QcCWl51x0+DbLw+JSnY/PHcayoL8viBa9eWfUxSGs7BZad/JgSjf4XK1qx6P9in66u2kMCAX1imLT2xiLygmc/MwU8Um6eWEIEzzNs+p4pGYg2pRQ1HWJ4ep588CAwEAAQ==-----END PUBLIC KEY-----'

print(public_pem.decode("utf-8"))

if public_key is None:
    raise ValueError("No valid public key could be extracted from the certificate chain.")

# 6. 使用提取的公钥对数据进行加密
ciphertext = encrypt_with_public_key(public_key, data_to_encrypt)

print("----->",data_to_encrypt.hex().upper())
# 输出加密后的结果（十六进制格式）
print("Encrypted data (hex):", ciphertext.hex().upper())


"""
aws payment-cryptography get-parameters-for-import --key-material-type KEY_CRYPTOGRAM --wrapping-key-algorithm RSA_2048


echo '{
    "KeyMaterial": {
        "KeyCryptogram": {
            "Exportable": true,
            "ImportToken": "import-token-3cie6srjri3k3c3l",
            "KeyAttributes": {
                "KeyAlgorithm": "TDES_2KEY",
                "KeyClass": "SYMMETRIC_KEY",
                "KeyModesOfUse": {
                    "Decrypt": true,
                    "DeriveKey": false,
                    "Encrypt": true,
                    "Generate": false,
                    "NoRestrictions": false,
                    "Sign": false,
                    "Unwrap": true,
                    "Verify": false,
                    "Wrap": true
                },
                "KeyUsage": "TR31_K0_KEY_ENCRYPTION_KEY"
            },
            "WrappedKeyCryptogram": "4848B0551ADCD61345A76D3ED19F37CCFFB7C71924274DE748BDC96F3DB1FE4DBFF7CFBBFF5079755639C1C041A6C4BCFE0EB7BF24CF3CB629C7F55BB817B1A355BC5972D9B2FE951A0F4F69689AB2E6D7D19547494808769E651BA09646ADDB86E257C989B7F88D57BA3A1CB627C4CF8913D8F0B78447774FD6388375BEB43DF6028C66887AEE6BBC02ECDC5829CB9B2C5B5713B598F8B5B118C16AC333CE4F578E0F3386B84726A85A1440BCC086264A71AFE25657F00925393A1ABDC3F0A146BFD132160FF51DCFDFAA176B990185708FACCF2686CAEBD8F315F03F2D996606901A246753F905CF5CD5943D14501EBA6E27DA58A089CFBC6E8B6853F4874C",
            "WrappingSpec": "RSA_OAEP_SHA_256"

        }
    }
}' | tee import-key-cryptogram.json

aws payment-cryptography import-key --cli-input-json file://import-key-cryptogram.json

"""