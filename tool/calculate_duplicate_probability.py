import math

def calculate_duplicate_probability(n, k=10):
    """
    计算在随机选取k个长度为n的16进制字符串时，至少有一对重复的概率。

    :param n: 每个16进制字符串的长度
    :param k: 选取的字符串数量，默认为10
    :return: 重复概率（百分比形式）
    """
    N = 16 ** n  # 可能的不同字符串总数

    if N <= 0:
        return 0.0

    # 当N很大时，使用近似公式
    exponent = - (k * (k - 1)) / (2 * N)
    P_no_duplicate = math.exp(exponent)
    P_duplicate = 1 - P_no_duplicate

    return P_duplicate * 100  # 转换为百分比

# 示例：计算长度为4到8的字符串的重复概率
for length in range(8, 11):
    prob = calculate_duplicate_probability(length)
    print(f"长度为 {length} 的16进制字符串，重复概率约为 {prob:.20f}%")
