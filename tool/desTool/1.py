from des3_utils import encrypt_3des, decrypt_3des

key_hex = "EAF4ADC2F734F115B008F8A151CB0DC4"
iv_hex  = "0000000000000000"

data_hex_cipher = "00C8A76E2D1B335CA2CE4AC735AF1217"

data_hex_plain="673D5DB57580F4BCA279515843B5A779"



# CBC 加密（NoPadding）
cipher_hex = encrypt_3des("CBC", key_hex, data_hex_plain, iv_hex, use_padding=False)
print("CBC cipher =", cipher_hex)

# CBC 解密（NoPadding）
plain_hex = decrypt_3des("CBC", key_hex, data_hex_cipher, iv_hex, use_padding=False)
print("CBC plain  =", plain_hex)

# ECB 加解密同理，只是不传 iv：
cipher_hex_ecb = encrypt_3des("ECB", key_hex, data_hex_plain, use_padding=False)
print("cipher_hex_ecb =",cipher_hex_ecb)

plain_hex_ecb = decrypt_3des("ECB", key_hex, data_hex_cipher, use_padding=False)
print("plain_hex_ecb =",plain_hex_ecb)