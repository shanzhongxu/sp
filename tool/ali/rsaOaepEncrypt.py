from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.serialization import load_der_public_key
import binascii


def rsa_oaep_encrypt(public_key_hex, plaintext):
    """
    使用RSA-OAEP算法加密数据

    Args:
        public_key_hex: 十六进制格式的公钥字符串
        plaintext: 要加密的明文数据（字符串）

    Returns:
        加密后的十六进制字符串
    """
    try:
        # 1. 将十六进制公钥转换为bytes
        public_key_bytes = binascii.unhexlify(public_key_hex)

        # 2. 加载公钥
        public_key = load_der_public_key(
            public_key_bytes,
            backend=default_backend()
        )

        # 3. 将明文转换为bytes（使用UTF-8编码）
        plaintext_bytes = plaintext.encode('utf-8')

        # 4. 使用RSA-OAEP进行加密
        # OAEP通常使用SHA-256作为哈希算法
        ciphertext = public_key.encrypt(
            plaintext_bytes,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )

        # 5. 将加密结果转换为十六进制字符串返回
        return binascii.hexlify(ciphertext).decode('utf-8')

    except Exception as e:
        print(f"加密过程出错: {e}")
        return None


# 你的公钥（十六进制格式）
public_key_hex = "3082020A0282020100EDD45D010FCC661C1CA7A612A9BA3C2CA41BDCC23A02C4386F7F29A0792B8473B9FA970FF5D5CB7EC5C226C4B682FAEF0E93A97D8B047594056CDE6E429F77EEE1C47DD6CE0581C85E015FBF4DBE3541BBD7C85CE88C2AA970AFB78A60F85F3A17E4EE2D17FA5822FD7C04970579C3B07374B9F6FB883C5880415F2AEB44F83077831D457314ED33CCF257D4F282F9343321478B1844C47D6B6E3991A992FE07BBE8872CF43EB5A77861A0215A75BC887DC35A581CB235CFAAA4D30D5BA039BC45C574F652E4EFD95CB9A3541106228669B996BF7C22ADC8C9AC522FF72296629437AFB918B2C2E1CD87C0D168E6D471ABB1EB16E9EE8D69153430865B566A6285B595D3E0F3D4679A7F7331FFBFA1DE10C24B461F73CFB6BE8F918A9E1BBBA5425001E9EEEE252D25CBEF8166C6F33D96EC0BBB052DB46CFC6DCB7868D5F714BF14C24C6C0FD6093170C9906E4C0A8D4E5AC25097D9ABE7C1A88B49BF24A50D25C764A4CF7ED448D6BFF9AE2D07D0118F12247A09F9054F6369FD9C30ED40184505FAC5B431EE7E3E50DC19CBAAAA164ADE74A5844440DE47B38A68B08A8B26AE224E3841C096979D71D3E0DB2F0F894A763F3C771ACA82FCBE205AF5E59F531486B3B05969DFC98128DFE172B5AB1E8FF629FAEAEDA4302017D6298B4F6C622F282673F33053C526E9E584204CF336CFA9E29198836A514351D62787A9E7CF0203010001"

# 要加密的数据
data_to_encrypt = "DD56C7FCD595ECC36C9DA770434A6735"

# 执行加密
encrypted_data = rsa_oaep_encrypt(public_key_hex, data_to_encrypt)

# 输出结果
if encrypted_data:
    print(f"原始数据: {data_to_encrypt}")
    print(f"加密后的数据（十六进制）: {encrypted_data}")