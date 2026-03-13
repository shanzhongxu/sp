"""
This script is intended to import/generate all the keys needed for the AWS Payment Cryptography demo
"""
import import_tr34_raw_key_to_apc as tr34
import import_tr31_raw_key_to_apc as tr31
import boto3

""" Key encryption key which will be used to import subsequent keys """
KEK = '79ADAEF3212AADCE312ACE422ACCFEFB'
""" KEK = '8A8349794C9EE9A4C2927098F249FED6' """

""" Base Derivation Key which will be used to generate DUKPT """
BDK = '8A8349794C9EE9A4C2927098F249FED6'
bdkAlias = 'alias/MerchantTerminal_BDK_workshop_test'

apc_client = boto3.client('payment-cryptography')

if __name__ == "__main__":

    print("")
    print("*********Importing a KEK for importing subsequent key import*********")
    print("")

    tr34_response = tr34.importTr34("ONLINE",KEK,"E","K0","B","","")
    print("KEK/KPBK/ZMK ARN:",tr34_response[0])

    print("")
    print("*********Importing a BDK for DUKPT*********")
    print("")
    response = tr31.importTR31(KEK,BDK,"E","B0","X","T","ONLINE",tr34_response[0],None,bdkAlias)
    print("BDK ARN:",response[0])
    print("Alias",response[1])

    print("")
    print("*********Done*********")
    print("")


"""
************************ DONE *****************
Imported Key: 79adaef3212aadce312ace422accfefb
Key Arn: arn:aws:payment-cryptography:us-east-1:849425078717:key/bxhhwmpasbomenmg
Reported KCV: 3C0A31
Calculated KCV: 3C0A31
Reported Type: TDES_2KEY
KEK/KPBK/ZMK ARN: arn:aws:payment-cryptography:us-east-1:849425078717:key/bxhhwmpasbomenmg
"""