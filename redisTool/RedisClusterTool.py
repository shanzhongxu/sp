from rediscluster import RedisCluster
import json
import sys
from datetime import timedelta


class RedisClusterTool:
    def __init__(self, startup_nodes, password=None, ssl=False):
        """
        初始化 Redis 集群工具类，创建 Redis 集群连接

        :param startup_nodes: Redis 集群的启动节点列表，格式为 [{'host': 'ip', 'port': port}, ...]
        :param password: 连接 Redis 集群的密码（如果有）
        :param ssl: 是否使用 SSL 连接
        """
        try:
            # 创建 Redis 集群客户端实例
            self.client = RedisCluster(
                startup_nodes=startup_nodes,
                decode_responses=True,
                password=password,
                ssl=ssl,
                skip_full_coverage_check=True  # 允许部分集群节点可用时也能连接
            )
            print("Successfully connected to Redis cluster.")
        except Exception as e:
            print(f"Failed to connect to Redis cluster: {e}")
            self.client = None

    def get_key_value(self, key):
        """
        根据指定的 key 获取 Redis 集群中的值，支持不同数据类型

        :param key: 要获取值的 key
        :return: key 对应的值，如果 key 不存在则返回 None
        """
        if self.client:
            try:
                # 获取 key 的数据类型
                key_type = self.client.type(key)
                if key_type == "none":
                    return ("none", None)
                elif key_type == "string":
                    return (key_type, self.client.get(key))
                elif key_type == "hash":
                    return (key_type, self.client.hgetall(key))
                elif key_type == "list":
                    return (key_type, self.client.lrange(key, 0, -1))
                elif key_type == "set":
                    return (key_type, self.client.smembers(key))
                elif key_type == "zset":
                    return (key_type, self.client.zrange(key, 0, -1, withscores=True))
                else:
                    print(f"Unsupported data type: {key_type}")
                    return (key_type, None)
            except Exception as e:
                print(f"Error getting value for key {key}: {e}")
        return ("error", None)

    def get_key_ttl(self, key):
        """
        获取指定 key 的剩余生存时间（TTL）

        :param key: 要查询的 key
        :return: 剩余秒数，-1 表示永不过期，-2 表示 key 不存在
        """
        if not self.client:
            print("Redis client is not initialized.")
            return None

        try:
            ttl = self.client.ttl(key)
            return ttl
        except Exception as e:
            print(f"Error getting TTL for key {key}: {e}")
            return None

    def set_key_value(self, key, value, data_type="string", expire_time=None):
        """
        向 Redis 集群中写入数据，支持不同数据类型

        :param key: 要设置的 key
        :param value: 要设置的值，根据数据类型不同，格式也不同
        :param data_type: 数据类型，支持 'string', 'hash', 'list', 'set', 'zset'
        :param expire_time: 过期时间（秒），None 表示不过期
        :return: 操作成功返回 True，失败返回 False
        """
        if not self.client:
            print("Redis client is not initialized.")
            return False

        try:
            if data_type == "string":
                # 处理字符串类型
                if isinstance(value, (dict, list)):
                    # 如果是字典或列表，自动序列化为 JSON 字符串
                    value = json.dumps(value)
                result = self.client.set(key, value)

            elif data_type == "hash":
                # 处理哈希类型
                result = self.client.hmset(key, value)

            elif data_type == "list":
                # 处理列表类型
                # 先清空原有列表
                self.client.delete(key)
                # 再批量添加元素
                if value:
                    self.client.rpush(key, *value)
                result = True

            elif data_type == "set":
                # 处理集合类型
                # 先清空原有集合
                self.client.delete(key)
                # 再批量添加元素
                if value:
                    self.client.sadd(key, *value)
                result = True

            elif data_type == "zset":
                # 处理有序集合类型
                # 先清空原有有序集合
                self.client.delete(key)
                # value 应为 [(member1, score1), (member2, score2), ...] 格式
                if value and all(len(item) == 2 for item in value):
                    # 将列表转换为 {member: score} 字典格式
                    score_dict = {item[0]: item[1] for item in value}
                    result = self.client.zadd(key, score_dict)
                else:
                    print("Invalid format for zset. Expected [(member, score), ...]")
                    return False
            else:
                print(f"Unsupported data type: {data_type}")
                return False

            # 设置过期时间（如果有）
            if result and expire_time:
                self.client.expire(key, expire_time)

            return bool(result)

        except Exception as e:
            print(f"Error setting value for key {key}: {e}")
            return False

    def delete_key(self, key):
        """
        从 Redis 集群中删除指定的 key

        :param key: 要删除的 key
        :return: 删除成功返回 True，失败返回 False
        """
        if not self.client:
            print("Redis client is not initialized.")
            return False

        try:
            # 删除 key 并返回删除的 key 数量
            deleted_count = self.client.delete(key)
            return deleted_count > 0
        except Exception as e:
            print(f"Error deleting key {key}: {e}")
            return False

    def close_connection(self):
        """
        关闭 Redis 集群连接
        """
        if self.client:
            try:
                self.client.close()
                print("Redis cluster connection closed.")
            except Exception as e:
                print(f"Error closing Redis cluster connection: {e}")


class RedisInteractiveCLI:
    def __init__(self, tool):
        """
        初始化 Redis 交互式命令行界面

        :param tool: RedisClusterTool 实例
        """
        self.tool = tool
        self.menu_options = {
            "1": self.get_value_interactive,
            "2": self.set_value_interactive,
            "3": self.delete_key_interactive,
            "4": self.list_keys_interactive,
            "5": self.get_info_interactive,
            "6": self.get_key_ttl_interactive,  # 新增：获取key的剩余时效
            "q": self.quit_program
        }

        # 添加数据类型映射字典，用于友好显示
        self.data_type_names = {
            "string": "字符串(String)",
            "hash": "哈希(Hash)",
            "list": "列表(List)",
            "set": "集合(Set)",
            "zset": "有序集合(Sorted Set)",
            "none": "键不存在",
            "error": "获取错误"
        }

    def display_menu(self):
        """显示主菜单"""
        print("\n" + "=" * 50)
        print("Redis 集群交互工具")
        print("=" * 50)
        print("1. 获取键值")
        print("2. 设置键值")
        print("3. 删除键")
        print("4. 列出所有键")
        print("5. 获取集群信息")
        print("6. 获取键的剩余时效(TTL)")  # 新增选项
        print("q. 退出程序")
        print("=" * 50)

    def get_value_interactive(self):
        """交互式获取键值"""
        key = input("请输入要获取的键: ").strip()
        if not key:
            print("键不能为空！")
            return

        # 获取数据类型和值
        data_type, value = self.tool.get_key_value(key)
        # 获取友好的数据类型名称
        friendly_type = self.data_type_names.get(data_type, data_type)

        if data_type == "none":
            print(f"键 '{key}' 不存在")
        elif data_type == "error":
            print(f"获取键 '{key}' 时发生错误")
        else:
            print(f"\n键 '{key}' 的信息:")
            print(f"数据类型: {friendly_type}")

            # 获取并显示TTL信息
            ttl = self.tool.get_key_ttl(key)
            if ttl is not None:
                if ttl == -1:
                    print("过期时间: 永不过期")
                elif ttl == -2:
                    print("过期时间: 键不存在")
                else:
                    # 转换为更友好的格式
                    days = ttl // 86400
                    hours = (ttl % 86400) // 3600
                    minutes = (ttl % 3600) // 60
                    seconds = ttl % 60

                    if days > 0:
                        print(f"过期时间: {days}天{hours}小时{minutes}分钟{seconds}秒 (剩余 {ttl} 秒)")
                    elif hours > 0:
                        print(f"过期时间: {hours}小时{minutes}分钟{seconds}秒 (剩余 {ttl} 秒)")
                    elif minutes > 0:
                        print(f"过期时间: {minutes}分钟{seconds}秒 (剩余 {ttl} 秒)")
                    else:
                        print(f"过期时间: {seconds}秒 (剩余 {ttl} 秒)")

            print(f"值内容:")
            self._print_value_formatted(value)

    def get_key_ttl_interactive(self):
        """交互式获取键的剩余时效"""
        key = input("请输入要查询的键: ").strip()
        if not key:
            print("键不能为空！")
            return

        ttl = self.tool.get_key_ttl(key)

        if ttl is None:
            print(f"获取键 '{key}' 的TTL失败")
        elif ttl == -2:
            print(f"键 '{key}' 不存在")
        elif ttl == -1:
            print(f"键 '{key}' 永不过期")
        else:
            # 转换为更友好的格式
            days = ttl // 86400
            hours = (ttl % 86400) // 3600
            minutes = (ttl % 3600) // 60
            seconds = ttl % 60

            print(f"\n键 '{key}' 的剩余时效:")
            print(f"剩余秒数: {ttl} 秒")

            if days > 0:
                print(f"友好显示: {days}天{hours}小时{minutes}分钟{seconds}秒")
            elif hours > 0:
                print(f"友好显示: {hours}小时{minutes}分钟{seconds}秒")
            elif minutes > 0:
                print(f"友好显示: {minutes}分钟{seconds}秒")
            else:
                print(f"友好显示: {seconds}秒")

            # 询问是否要设置新的过期时间
            set_new_ttl = input("\n是否要设置新的过期时间？(y/n): ").strip().lower()
            if set_new_ttl == 'y':
                new_ttl_input = input("请输入新的过期时间（秒）: ").strip()
                try:
                    new_ttl = int(new_ttl_input)
                    if new_ttl > 0:
                        if self.tool.client.expire(key, new_ttl):
                            print(f"键 '{key}' 的过期时间已更新为 {new_ttl} 秒")
                        else:
                            print(f"更新键 '{key}' 的过期时间失败")
                    else:
                        print("过期时间必须大于0")
                except ValueError:
                    print("无效的数值，请输入整数")

    def set_value_interactive(self):
        """交互式设置键值"""
        key = input("请输入要设置的键: ").strip()
        if not key:
            print("键不能为空！")
            return

        print("\n请选择数据类型:")
        print("1. 字符串 (String)")
        print("2. 哈希 (Hash)")
        print("3. 列表 (List)")
        print("4. 集合 (Set)")
        print("5. 有序集合 (ZSet)")

        type_choice = input("请输入选项 (1-5): ").strip()

        data_type_mapping = {
            "1": "string",
            "2": "hash",
            "3": "list",
            "4": "set",
            "5": "zset"
        }

        data_type = data_type_mapping.get(type_choice, "string")

        print(f"\n输入 {data_type} 类型的值:")

        if data_type == "string":
            value = input("请输入字符串值: ").strip()
            # 尝试解析为 JSON
            try:
                parsed_value = json.loads(value)
                if isinstance(parsed_value, (dict, list)):
                    value = parsed_value
            except json.JSONDecodeError:
                pass  # 不是有效的 JSON，使用原始字符串

        elif data_type == "hash":
            value = {}
            print("输入哈希字段和值（每行输入一个字段值对，空行结束）")
            print("格式: 字段名=值")
            while True:
                line = input("> ").strip()
                if not line:
                    break
                try:
                    field, val = line.split("=", 1)
                    value[field] = val
                except ValueError:
                    print("格式错误，请使用 '字段名=值' 格式")

        elif data_type in ["list", "set"]:
            value = []
            print(f"输入{data_type}元素（每行一个元素，空行结束）")
            while True:
                line = input("> ").strip()
                if not line:
                    break
                value.append(line)

            if data_type == "set":
                value = set(value)  # 转换为集合去重

        elif data_type == "zset":
            value = []
            print("输入有序集合元素（每行一个元素，空行结束）")
            print("格式: 成员=分数")
            while True:
                line = input("> ").strip()
                if not line:
                    break
                try:
                    member, score = line.split("=", 1)
                    value.append((member, float(score)))
                except ValueError:
                    print("格式错误，请使用 '成员=分数' 格式")

        expire_input = input("请输入过期时间（秒，留空表示不过期）: ").strip()
        expire_time = int(expire_input) if expire_input else None

        if self.tool.set_key_value(key, value, data_type, expire_time):
            print(f"键 '{key}' 设置成功！")
        else:
            print(f"键 '{key}' 设置失败！")

    def delete_key_interactive(self):
        """交互式删除键"""
        key = input("请输入要删除的键: ").strip()
        if not key:
            print("键不能为空！")
            return

        confirm = input(f"确定要删除键 '{key}' 吗？(y/n): ").strip().lower()
        if confirm == 'y':
            if self.tool.delete_key(key):
                print(f"键 '{key}' 删除成功！")
            else:
                print(f"键 '{key}' 删除失败或不存在！")
        else:
            print("删除操作已取消。")

    def list_keys_interactive(self):
        """交互式列出所有键"""
        pattern = input("请输入匹配模式（留空表示匹配所有，支持通配符*）: ").strip()
        pattern = pattern if pattern else "*"

        try:
            keys = self.tool.client.keys(pattern)
            if not keys:
                print(f"未找到匹配 '{pattern}' 的键。")
                return

            print(f"找到 {len(keys)} 个匹配的键:")
            for i, key in enumerate(keys, 1):
                # 获取每个键的数据类型
                data_type = self.tool.client.type(key)
                friendly_type = self.data_type_names.get(data_type, data_type)

                # 获取TTL信息
                ttl = self.tool.get_key_ttl(key)
                ttl_info = ""
                if ttl == -1:
                    ttl_info = "[永不过期]"
                elif ttl == -2:
                    ttl_info = "[不存在]"
                elif ttl > 0:
                    if ttl < 3600:
                        ttl_info = f"[{ttl}秒]"
                    else:
                        hours = ttl // 3600
                        ttl_info = f"[{hours}小时]"

                print(f"{i}. {key} ({friendly_type}) {ttl_info}")

            view_option = input("是否查看某个键的值？(输入编号，或留空返回): ").strip()
            if view_option and view_option.isdigit():
                index = int(view_option) - 1
                if 0 <= index < len(keys):
                    selected_key = keys[index]
                    data_type, value = self.tool.get_key_value(selected_key)

                    if data_type == "none":
                        print(f"键 '{selected_key}' 不存在")
                    elif data_type == "error":
                        print(f"获取键 '{selected_key}' 时发生错误")
                    else:
                        friendly_type = self.data_type_names.get(data_type, data_type)
                        print(f"\n键 '{selected_key}' 的信息:")
                        print(f"数据类型: {friendly_type}")

                        # 获取并显示TTL信息
                        ttl = self.tool.get_key_ttl(selected_key)
                        if ttl is not None:
                            if ttl == -1:
                                print("过期时间: 永不过期")
                            elif ttl == -2:
                                print("过期时间: 键不存在")
                            else:
                                days = ttl // 86400
                                hours = (ttl % 86400) // 3600
                                minutes = (ttl % 3600) // 60
                                seconds = ttl % 60
                                print(f"过期时间: {ttl} 秒 ({days}天{hours}小时{minutes}分钟{seconds}秒)")

                        print(f"值内容:")
                        self._print_value_formatted(value)
                else:
                    print("无效的编号！")

        except Exception as e:
            print(f"列出键时发生错误: {e}")

    def get_info_interactive(self):
        """获取 Redis 集群信息"""
        try:
            info = self.tool.client.info()
            print("\nRedis 集群信息:")
            for section, details in info.items():
                print(f"\n[{section}]")
                for key, value in details.items():
                    print(f"  {key}: {value}")
        except Exception as e:
            print(f"获取集群信息时发生错误: {e}")

    def quit_program(self):
        """退出程序"""
        print("感谢使用 Redis 集群交互工具！")
        self.tool.close_connection()
        sys.exit(0)

    def _print_value_formatted(self, value):
        """格式化打印值"""
        if isinstance(value, (dict, list, set, tuple)):
            try:
                # 尝试 JSON 格式化输出
                print(json.dumps(value, indent=2, ensure_ascii=False))
            except (TypeError, ValueError):
                # 无法 JSON 序列化，使用普通打印
                print(value)
        else:
            print(value)

    def run(self):
        """运行交互式 CLI"""
        if not self.tool.client:
            print("无法连接到 Redis 集群，程序退出。")
            return

        while True:
            self.display_menu()
            choice = input("请输入选项: ").strip().lower()

            if choice in self.menu_options:
                self.menu_options[choice]()
            else:
                print("无效的选项，请重新输入！")


if __name__ == "__main__":
    # 定义 Redis 集群的启动节点列表
    startup_nodes = [
        {"host": "22.50.4.197", "port": 6379},
        {"host": "22.50.4.197", "port": 6380},
        {"host": "22.50.4.198", "port": 6379},
        {"host": "22.50.4.198", "port": 6380},
        {"host": "22.50.4.199", "port": 6379},
        {"host": "22.50.4.199", "port": 6380}
    ]

    # 创建 Redis 集群工具类实例
    redis_tool = RedisClusterTool(startup_nodes)

    # 创建交互式 CLI 实例并运行
    cli = RedisInteractiveCLI(redis_tool)
    cli.run()