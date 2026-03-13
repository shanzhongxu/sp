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
#gnaivr5usgmop3ef
kbpk = bytes.fromhex("8C878B5CF962AAE8242FEDDEBC112B9B")
wrappedKey = "B0120B1TX00S0100KS18E1A1F2AAF68043C000025240BA04F611916296F13987CD1D5E58C86DF01A53B27C4F2E214D83F1D3045EFB3F7217B548D987"
result = psec.tr31.unwrap(kbpk,wrappedKey)
header, data = result
print(header)
print("key_usage:"+header.key_usage)
print("mode_of_use:"+header.mode_of_use)
print("algorithm:"+header.algorithm)
print("exportability:"+header.exportability)
print(header.blocks)
print(data.hex().upper())

