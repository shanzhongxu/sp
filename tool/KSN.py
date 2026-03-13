class DUKPTCounter:
    def __init__(self, initial_ksn: str):
        """
        初始化DUKPT计数器
        :param initial_ksn: 初始10字节KSN，作为16进制字符串传入（例如：'FFFF98765432100000'）
        """
        # 将KSN转换为二进制数据，假设传入的KSN是16进制字符串
        self.ksn = int(initial_ksn, 16)
        self.counter_mask = (1 << 21) - 1  # 21位计数器掩码，确保计数器只占用21位
        self.transaction_counter = self.ksn & self.counter_mask  # 提取初始的事务计数器

    def increment_counter(self):
        """
        每次加一并更新 KSN 的计数器部分。
        """
        # 增加计数器
        self.transaction_counter += 1

        # 检查是否超过最大值（2^21 - 1）
        if self.transaction_counter > self.counter_mask:
            raise OverflowError("Transaction counter exceeded its limit!")

        # 更新 KSN 的计数器部分，其他部分保持不变
        # 清除旧的计数器部分并设置新的计数器值
        self.ksn = (self.ksn & ~self.counter_mask) | self.transaction_counter

    def get_current_ksn(self):
        """
        获取当前的KSN，返回16进制字符串形式
        """
        return f"{self.ksn:016X}"  # 格式化为16个16进制字符

# 示例用法：
if __name__ == "__main__":
    # 假设初始KSN是 'FFFF98765432100000'
    dukpt = DUKPTCounter('FFFF98765432100000')

    # 模拟交易，增加事务计数器
    try:
        for i in range(10):  # 假设我们模拟10次交易
            dukpt.increment_counter()
            print(f"Transaction {i+1}: Current KSN: {dukpt.get_current_ksn()}")
    except OverflowError as e:
        print(e)
