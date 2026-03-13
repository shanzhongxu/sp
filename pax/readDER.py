import base64
import re

def cert_to_base64(filename):
    """
    读取证书文件（支持PEM/DER格式），返回带PEM头尾的Base64字符串
    """
    with open(filename, 'rb') as cert_file:
        content = cert_file.read()
        try:
            text = content.decode('utf-8')
            if '-----BEGIN CERTIFICATE-----' in text:
                # 提取PEM内容并标准化换行
                match = re.search(
                    r'-----BEGIN CERTIFICATE-----\s*(.*?)\s*-----END CERTIFICATE-----',
                    text,
                    re.DOTALL
                )
                if not match:
                    raise ValueError("无效的PEM格式")
                base64_body = match.group(1).replace('\n', '').replace('\r', '')
                # 重新格式化每64字符换行
                formatted = '\n'.join(base64_body[i:i+64] for i in range(0, len(base64_body), 64))
                return f"-----BEGIN CERTIFICATE-----\n{formatted}\n-----END CERTIFICATE-----"
            else:
                raise ValueError("文件不是有效的PEM或DER证书")
        except UnicodeDecodeError:
            # 处理DER格式
            base64_body = base64.b64encode(content).decode('utf-8')
            formatted = '\n'.join(base64_body[i:i+64] for i in range(0, len(base64_body), 64))
            return f"-----BEGIN CERTIFICATE-----\n{formatted}\n-----END CERTIFICATE-----"

#openssl  der转换pem
# openssl x509 -inform DER -in "PAX OCA DEV01.cer" -out paxrocadev01.pem -force

# 正确用法示例
base64_str = cert_to_base64('/Users/shanzhongxu/Downloads/pax/PAX RCA R01.cer')
print(base64_str)

base64_str = cert_to_base64('/Users/shanzhongxu/Downloads/pax/PAX OCA DEV01.cer')
print(base64_str)

base64_str = cert_to_base64('/Users/shanzhongxu/Downloads/pax/LKI KEY EXCHANGE - RSA TEST.crt')
print(base64_str)

