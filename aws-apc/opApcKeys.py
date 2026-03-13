import boto3

# 创建一个 AWS Payment Cryptography 客户端
client = boto3.client('payment-cryptography')

# 初始化要删除的天数
delete_key_in_days = 3

try:
    # 获取状态为 'CREATE_COMPLETE' 的所有密钥
    response = client.list_keys(
        KeyState='CREATE_COMPLETE',
        MaxResults=99
    )

    # 提取所有密钥的 ARN
    key_arns = [key['KeyArn'] for key in response['Keys']]

    # 如果有多页结果，继续获取
    while 'NextToken' in response:
        response = client.list_keys(
            KeyState='CREATE_COMPLETE',
            NextToken=response['NextToken'],
            MaxResults=99
        )
        key_arns.extend([key['KeyArn'] for key in response['Keys']])

    print(f"Found {len(key_arns)} keys to delete.")

    # 删除所有列出的密钥
    for key_arn in key_arns:
        try:
            delete_response = client.delete_key(
                KeyIdentifier=key_arn,
                DeleteKeyInDays=delete_key_in_days
            )
            print(f"Delete initiated for KeyArn: {key_arn} with response: {delete_response}")
        except client.exceptions.ValidationException as e:
            print(f"Validation error for KeyArn: {key_arn} - {e}")
        except client.exceptions.ResourceNotFoundException as e:
            print(f"Key not found: {key_arn} - {e}")
        except Exception as e:
            print(f"Unexpected error when deleting {key_arn}: {e}")

except client.exceptions.ValidationException as e:
    print(f"Validation error when listing keys: {e}")
except Exception as e:
    print(f"Unexpected error when listing keys: {e}")

print("删除完成！")