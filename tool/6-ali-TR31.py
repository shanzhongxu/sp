from Crypto.Cipher import DES3
from Crypto.Util.Padding import unpad, pad

import psec
import binascii


kbpk = bytes.fromhex("7D9BAD445770FC7DB15F90EC5968ABC0")
# key_block = "B0096K0TB00E0000BE34F5E409F81A8E8C40921B2090C8E8506A7780192FF43437D9AD1BB851DBB7680F78E508BC1A3F"



def constructTr31Header(algo,exportMode,keyType,modeOfUse):

    versionID = 'D' if algo == 'A' else 'B'
    length = '9999' #this library will overwrite it with the correct value

    header = versionID + length + keyType + algo + modeOfUse + "00" + exportMode + "0000"

    header = psec.tr31.Header(
        version_id=versionID,     # Version B as recommended for TDES
        key_usage=keyType,     # PIN Encryption
        algorithm=algo,      # TDES
        mode_of_use=modeOfUse,    # Encryption only
        version_num="00",   # No version
        exportability=exportMode
    )

    return header


# print("--------wrap-----------")
# binaryWkKey = "8C878B5CF962AAE8242FEDDEBC112B9B"
# # kbpk = "7D9BAD445770FC7DB15F90EC5968ABC0"
# kbpk = "5DFD64511753FA8800000000000000003D9FB72B"
# algorithm = "T"
# exportmode = "E"
# keytype = "K0"
# modeofuse = "B"
# kbpkkey = binascii.unhexlify(kbpk.replace(" ", ""))
# header  = constructTr31Header(algorithm, exportmode, keytype, modeofuse)
# # header.blocks["KK"]="V"
# binaryWkKey = binascii.unhexlify(binaryWkKey.replace(" ", ""))
# wrappedKey = (psec.tr31.wrap(kbpk=kbpkkey, header=header,key=binaryWkKey)).upper()
# print(header)
# print(header.blocks)
# print(wrappedKey)


print("--------unwrap-----------")
kbpk = bytes.fromhex("AAAAAAAAAAAAAAAA5555555555555555")
# wrappedKey = "B0104B1TX00S0100KS18FFFF9876543210E10004696BBE9FD4804074AB0DD2C831B517518CA4208AC719319814C88904C6A07B73" #IPEK
wrappedKey = "B0080K0TB00N0000AAD4830313222467AF7024D4CA8FD384D3B43CF8A06E59FDC161A2E56204E0C4"
result = psec.tr31.unwrap(kbpk,wrappedKey)
header, data = result
print(header)
print("key_usage:"+header.key_usage)
print("mode_of_use:"+header.mode_of_use)
print("algorithm:"+header.algorithm)
print("exportability:"+header.exportability)
print(header.blocks)
print(data.hex().upper())

"""
--------unwrap-----------
B0016B1TX00S0000
key_usage:B1
mode_of_use:X
algorithm:T
exportability:S
{}
25D934451C1C29513897AB4057CBF238
"""