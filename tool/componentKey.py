def xor_hex(component1, component2):
    # 转换为整数进行 XOR 操作，然后再转回 16 进制
    return hex(int(component1, 16) ^ int(component2, 16))

component1 = "31F28CEAD6DCF7E3C7D05823348C43FB"
component2 = "32E68676B0C768265BBC07197F088037"

result = xor_hex(component1, component2).upper()
print(result)
