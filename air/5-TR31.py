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
binaryWkKey = "8C878B5CF962AAE8242FEDDEBC112B9B"
kbpk = "7D9BAD445770FC7DB15F90EC5968ABC0"
algorithm = "T"
exportmode = "E"
keytype = "K0"
modeofuse = "B"
# kbpkkey = binascii.unhexlify(kbpk.replace(" ", ""))
# header  = constructTr31Header(algorithm, exportmode, keytype, modeofuse)
# # header.blocks["KK"]="V"
# binaryWkKey = binascii.unhexlify(binaryWkKey.replace(" ", ""))
# wrappedKey = (psec.tr31.wrap(kbpk=kbpkkey, header=header,key=binaryWkKey)).upper()
# print(header)
# print(header.blocks)
# print(wrappedKey)


print("--------unwrap-----------")
kbpk = bytes.fromhex("82EB3F415F69D490B1C5D2E818B2FF5A")
wrappedKey = "B0080P0TB00N0000BC910CEB52E304620B1D9C5FA86F2395BF60671BEE4E4E2B67BD80F688A2CF67"
result = psec.tr31.unwrap(kbpk,wrappedKey)
header, data = result
print(header)
print(header.blocks)
print(data.hex().upper())

