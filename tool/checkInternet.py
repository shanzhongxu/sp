#!/usr/bin/env python3
"""
增强版端口协议检测工具
针对 22.50.2.235:6665 端口的特定检测
"""

import socket
import ssl
import http.client
import struct
import time
import json
import re
import sys
from typing import Optional, Dict, Any, List


class EnhancedPortDetector:
    def __init__(self, target_ip: str = "22.50.2.235", target_port: int = 6665, timeout: int = 5):
        self.target_ip = target_ip
        self.target_port = target_port
        self.timeout = timeout
        self.results = {
            "target": f"{target_ip}:{target_port}",
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }

    def test_connection(self) -> bool:
        """测试TCP连接"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((self.target_ip, self.target_port))
            sock.close()
            return result == 0
        except Exception as e:
            self.results["connection_error"] = str(e)
            return False

    def get_initial_response(self) -> Optional[str]:
        """获取初始响应（如果有）"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            sock.connect((self.target_ip, self.target_port))

            # 设置非阻塞模式以等待可能的响应
            sock.setblocking(False)

            data = b""
            start_time = time.time()
            while time.time() - start_time < 3:  # 最多等待3秒
                try:
                    chunk = sock.recv(1024)
                    if chunk:
                        data += chunk
                    else:
                        break
                except BlockingIOError:
                    time.sleep(0.1)
                except Exception:
                    break

            sock.close()

            if data:
                response = data.decode('utf-8', errors='ignore').strip()
                self.results["initial_response"] = response
                return response
        except Exception as e:
            self.results["initial_response_error"] = str(e)

        return None

    def test_protocol_with_probe(self, probe_name: str, probe_data: bytes, wait_time: float = 1.0) -> Dict[str, Any]:
        """使用探测数据测试协议"""
        result = {
            "probe_name": probe_name,
            "has_response": False,
            "response_hex": "",
            "response_text": ""
        }

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            sock.connect((self.target_ip, self.target_port))

            # 首先接收可能的初始数据
            try:
                sock.setblocking(False)
                initial = sock.recv(1024)
                if initial:
                    result["initial_data"] = initial.decode('utf-8', errors='ignore')
            except:
                pass

            sock.setblocking(True)
            sock.settimeout(self.timeout)

            # 发送探测数据
            sock.sendall(probe_data)

            # 等待响应
            response = b""
            start_time = time.time()

            while time.time() - start_time < wait_time:
                try:
                    chunk = sock.recv(1024)
                    if chunk:
                        response += chunk
                    else:
                        break
                except socket.timeout:
                    break
                except Exception:
                    break

            sock.close()

            if response:
                result["has_response"] = True
                result["response_hex"] = response.hex()
                result["response_text"] = response.decode('utf-8', errors='ignore')
                result["response_length"] = len(response)

        except Exception as e:
            result["error"] = str(e)

        return result

    def run_comprehensive_test(self) -> Dict[str, Any]:
        """运行全面的协议测试"""
        print(f"🔍 开始全面检测 {self.target_ip}:{self.target_port}")
        print("=" * 60)

        # 1. 测试连接
        print("1. 测试TCP连接...", end=" ")
        if self.test_connection():
            print("✅ 成功")
            self.results["tcp_connected"] = True
        else:
            print("❌ 失败")
            self.results["tcp_connected"] = False
            return self.results

        # 2. 获取初始响应
        print("2. 获取初始响应...", end=" ")
        initial = self.get_initial_response()
        if initial:
            print(f"✅ 收到: {initial[:50]}...")
        else:
            print("⚠️  无响应")

        # 3. 定义各种协议探测
        probes = [
            # IRC相关探测
            ("IRC_NICK", b"NICK TestUser\r\n"),
            ("IRC_USER", b"USER TestUser 0 * :Test User\r\n"),
            ("IRC_FULL", b"NICK TestBot\r\nUSER TestBot 0 * :Testing\r\n"),

            # HTTP相关探测
            ("HTTP_GET", b"GET / HTTP/1.1\r\nHost: 22.50.2.235\r\n\r\n"),
            ("HTTP_HEAD", b"HEAD / HTTP/1.1\r\nHost: 22.50.2.235\r\n\r\n"),

            # 游戏协议探测
            ("MINECRAFT_PING", b'\xFE\x01'),
            ("QUAKE_STATUS", b'\xFF\xFF\xFF\xFFstatus\x00'),
            ("SOURCE_QUERY", b'\xFF\xFF\xFF\xFFTSource Engine Query\x00'),

            # 通用协议探测
            ("HELP", b"HELP\r\n"),
            ("INFO", b"INFO\r\n"),
            ("STATUS", b"STATUS\r\n"),
            ("VERSION", b"VERSION\r\n"),

            # 二进制协议探测
            ("BINARY_00", b'\x00' * 4),
            ("BINARY_FF", b'\xFF' * 4),
            ("BINARY_01", b'\x01\x02\x03\x04'),

            # 可能的自定义协议
            ("LOGIN", b"LOGIN guest guest\r\n"),
            ("AUTH", b"AUTH PLAIN\r\n"),
            ("PING", b"PING\r\n"),

            # 尝试用户之前发送的数据
            ("USER_223", b"223\r\n"),
            ("USER_44444444", b"44444444\r\n"),
        ]

        print("3. 执行协议探测...")
        print("-" * 40)

        protocol_results = []

        for probe_name, probe_data in probes:
            print(f"  测试 {probe_name:15}...", end=" ")
            result = self.test_protocol_with_probe(probe_name, probe_data, wait_time=2.0)

            if result.get("has_response"):
                response_preview = result["response_text"][:30].replace('\n', '\\n').replace('\r', '\\r')
                print(f"✅ 有响应: {response_preview}")
                result["success"] = True
            else:
                print("❌ 无响应")
                result["success"] = False

            protocol_results.append(result)
            time.sleep(0.1)  # 避免洪水攻击

        self.results["protocol_tests"] = protocol_results

        # 4. 分析结果
        print("\n4. 结果分析")
        print("-" * 40)

        successful_tests = [r for r in protocol_results if r.get("success")]

        if not successful_tests:
            print("⚠️  所有探测均无响应")
            print("   可能的原因：")
            print("   - 服务需要特定的握手协议")
            print("   - 服务有频率限制")
            print("   - 需要身份验证")
            print("   - 端口监听但不提供服务")
        else:
            print(f"✅ 有 {len(successful_tests)} 个探测收到了响应")

            for test in successful_tests:
                print(f"\n   [{test['probe_name']}] 响应分析:")
                response = test.get("response_text", "")

                # 分析响应特征
                if "NICK" in response or "USER" in response or "PING" in response:
                    print("    特征: 疑似IRC协议")

                if "HTTP/" in response or "Content-Type:" in response:
                    print("    特征: 疑似HTTP协议")

                if "version" in response.lower() or "server" in response.lower():
                    print("    特征: 包含版本信息")

                if len(response) > 100:
                    print(f"    长度: {len(response)} 字符")

                # 显示部分响应
                lines = response.split('\n')[:3]
                for line in lines:
                    if line.strip():
                        print(f"    {line[:60]}")

        return self.results

    def interactive_mode(self):
        """交互式测试模式"""
        print(f"\n🚀 进入交互式测试模式: {self.target_ip}:{self.target_port}")
        print("命令:")
        print("  send <文本>    - 发送文本")
        print("  hex <十六进制> - 发送十六进制数据")
        print("  test <名称>    - 运行预定义测试")
        print("  list          - 显示可用的测试")
        print("  quit          - 退出")
        print("-" * 60)

        # 预定义的测试
        predefined_tests = {
            "irc": b"NICK TestUser\r\nUSER TestUser 0 * :Test User\r\nLIST\r\n",
            "http": b"GET / HTTP/1.1\r\nHost: 22.50.2.235\r\nUser-Agent: Mozilla/5.0\r\n\r\n",
            "ssl": b"\x16\x03\x01\x00\x75\x01\x00\x00\x71\x03\x03",  # TLS ClientHello 简化版
            "game": b'\xFE\x01',  # Minecraft ping
            "binary": b'\x00\x01\x02\x03\x04\x05',
            "help": b"HELP\r\n",
            "info": b"INFO\r\n",
            "login": b"LOGIN\r\n",
        }

        while True:
            try:
                cmd = input("\n> ").strip()

                if cmd.lower() in ['quit', 'exit', 'q']:
                    print("退出交互模式")
                    break

                elif cmd.lower() == 'list':
                    print("可用的测试:")
                    for name in predefined_tests.keys():
                        print(f"  {name}")

                elif cmd.startswith('test '):
                    test_name = cmd[5:].strip()
                    if test_name in predefined_tests:
                        print(f"执行测试: {test_name}")
                        result = self.test_protocol_with_probe(
                            test_name,
                            predefined_tests[test_name],
                            wait_time=3.0
                        )
                        self.display_response(result)
                    else:
                        print(f"未知测试: {test_name}")

                elif cmd.startswith('send '):
                    text = cmd[5:].strip()
                    data = text.encode('utf-8')
                    print(f"发送文本: {text}")
                    result = self.test_protocol_with_probe(
                        "user_input",
                        data,
                        wait_time=3.0
                    )
                    self.display_response(result)

                elif cmd.startswith('hex '):
                    hex_str = cmd[4:].strip().replace(' ', '')
                    try:
                        data = bytes.fromhex(hex_str)
                        print(f"发送十六进制: {hex_str}")
                        result = self.test_protocol_with_probe(
                            "hex_input",
                            data,
                            wait_time=3.0
                        )
                        self.display_response(result)
                    except ValueError:
                        print("错误: 无效的十六进制字符串")

                elif cmd == '':
                    continue

                else:
                    print(f"未知命令: {cmd}")
                    print("输入 'help' 查看可用命令")

            except KeyboardInterrupt:
                print("\n退出交互模式")
                break
            except Exception as e:
                print(f"错误: {e}")

    def display_response(self, result: Dict[str, Any]):
        """显示响应结果"""
        if result.get("has_response"):
            print(f"✅ 收到响应 ({result.get('response_length', 0)} 字节)")

            # 显示文本
            text = result.get("response_text", "")
            if text:
                print("\n文本响应:")
                print("-" * 40)
                print(text[:500])  # 限制显示长度
                if len(text) > 500:
                    print(f"... (还有 {len(text) - 500} 个字符)")

            # 显示十六进制
            hex_str = result.get("response_hex", "")
            if hex_str:
                print(f"\n十六进制: {hex_str[:100]}...")

            print("-" * 40)
        else:
            print("❌ 无响应")
            if "error" in result:
                print(f"错误: {result['error']}")

    def analyze_and_suggest(self):
        """分析结果并给出建议"""
        print("\n" + "=" * 60)
        print("分析报告")
        print("=" * 60)

        # 收集所有成功的测试
        successful_tests = []
        if "protocol_tests" in self.results:
            successful_tests = [
                t for t in self.results["protocol_tests"]
                if t.get("success")
            ]

        if not successful_tests:
            print("\n🔍 检测结果: 所有探测均无响应")
            print("\n💡 建议:")
            print("1. 服务可能需要特定的客户端或协议")
            print("2. 尝试使用专门的客户端软件")
            print("3. 可能是需要身份验证的服务")
            print("4. 考虑使用抓包工具分析流量")
            print("\n🛠️  下一步:")
            print("- 使用 Wireshark/tcpdump 抓包分析")
            print("- 查找该端口的已知服务信息")
            print("- 联系服务管理员获取协议文档")
        else:
            print(f"\n🔍 检测结果: {len(successful_tests)} 个探测有响应")

            # 分析响应特征
            protocols_suspected = set()

            for test in successful_tests:
                response = test.get("response_text", "").lower()
                probe_name = test.get("probe_name", "")

                # 基于响应内容判断
                if any(word in response for word in ["welcome", "nick", "user", "ping :"]):
                    protocols_suspected.add("IRC")

                if "http/" in response or "content-type:" in response:
                    protocols_suspected.add("HTTP")

                if any(word in response for word in ["version", "server", "players"]):
                    protocols_suspected.add("Game Server")

                # 基于探测名称判断
                if "IRC" in probe_name and test["success"]:
                    protocols_suspected.add("IRC")
                if "HTTP" in probe_name and test["success"]:
                    protocols_suspected.add("HTTP")

            print(f"\n🎯 可能的协议: {', '.join(protocols_suspected) if protocols_suspected else '未知'}")

            print("\n💡 建议:")
            if "IRC" in protocols_suspected:
                print("1. 尝试使用IRC客户端连接:")
                print("   brew install irssi")
                print("   irssi -c 22.50.2.235 -p 6665")
                print("   或使用图形客户端如 LimeChat")

            if "HTTP" in protocols_suspected:
                print("2. 通过浏览器访问:")
                print("   http://22.50.2.235:6665")

            if "Game Server" in protocols_suspected:
                print("3. 可能是游戏服务器:")
                print("   查找使用6665端口的游戏")
                print("   尝试相应的游戏客户端")

            if not protocols_suspected:
                print("1. 服务使用自定义协议")
                print("2. 需要进一步分析响应格式")
                print("3. 考虑反向工程或查找文档")

            print("\n🛠️  推荐工具:")
            print("- Wireshark: 抓包分析")
            print("- netcat: 手动测试")
            print("- Python socket: 自定义客户端")

    def save_results(self, filename: str = "port_scan_results.json"):
        """保存结果到JSON文件"""
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False, default=str)
        print(f"\n📁 结果已保存到: {filename}")


def main():
    """主函数"""
    print("=" * 60)
    print("增强版端口协议检测工具")
    print(f"目标: 22.50.2.235:6665")
    print("=" * 60)

    # 创建检测器
    detector = EnhancedPortDetector()

    # 运行检测
    # results = detector.run_comprehensive_test()

    # 分析并给出建议
    # detector.analyze_and_suggest()

    # 保存结果
    # detector.save_results()

    # 询问是否进入交互模式
    print("\n是否进入交互测试模式? (y/n): ", end="")
    choice = input().strip().lower()

    if choice == 'y':
        detector.interactive_mode()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n程序被用户中断")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ 程序出错: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)