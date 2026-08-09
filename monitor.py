import time
import threading
from datetime import datetime
from collections import defaultdict
import config
from database import PingDatabase
from utils import setup_logger, ping_ip, generate_report, save_report


class IPMonitor:
    """IP地址监控类"""

    def __init__(self):
        self.logger = setup_logger()
        self.db = PingDatabase()
        self.running = False
        self.ip_status = {}  # 当前状态
        self.ip_failure_count = defaultdict(int)  # 连续失败次数
        self.lock = threading.Lock()

    def start_monitor(self):
        """启动监控"""
        self.running = True
        self.logger.info("=" * 50)
        self.logger.info("开始监控 IP 地址...")
        self.logger.info(f"监控的 IP 地址: {config.MONITOR_IPS}")
        self.logger.info(f"检测间隔: {config.PING_INTERVAL} 秒")
        self.logger.info("=" * 50)

        # 启动监控线程
        monitor_thread = threading.Thread(target=self._monitor_loop, daemon=False)
        monitor_thread.start()

        # 启动报告生成线程
        report_thread = threading.Thread(target=self._report_loop, daemon=False)
        report_thread.start()

        # 启动交互式命令处理线程
        command_thread = threading.Thread(target=self._handle_commands, daemon=True)
        command_thread.start()

        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop_monitor()

    def _monitor_loop(self):
        """监控循环"""
        while self.running:
            try:
                current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

                for ip in config.MONITOR_IPS:
                    # 执行ping
                    status, response_time, error_msg = ping_ip(ip)

                    # 记录到数据库
                    self.db.record_ping(ip, status, response_time, error_msg)

                    # 检测状态变化
                    old_status = self.ip_status.get(ip)

                    if status == 'offline':
                        self.ip_failure_count[ip] += 1
                    else:
                        self.ip_failure_count[ip] = 0

                    # 判定状态（连续失败达到阈值）
                    if self.ip_failure_count[ip] >= config.FAILURE_THRESHOLD:
                        current_status = 'offline'
                    else:
                        current_status = status

                    # 记录状态变化
                    if old_status is not None and old_status != current_status:
                        self.db.record_status_change(ip, old_status, current_status)
                        self.logger.warning(
                            f"[{current_time}] {ip} 状态变化: {old_status} -> {current_status}"
                        )

                    self.ip_status[ip] = current_status

                    # 日志输出
                    if response_time:
                        self.logger.info(
                            f"[{current_time}] {ip}: {current_status} (响应时间: {response_time:.1f}ms)"
                        )
                    else:
                        self.logger.info(f"[{current_time}] {ip}: {current_status}")

                time.sleep(config.PING_INTERVAL)

            except Exception as e:
                self.logger.error(f"监控循环出错: {e}")
                time.sleep(config.PING_INTERVAL)

    def _report_loop(self):
        """每小时生成一次报告"""
        last_report_time = time.time()

        while self.running:
            try:
                current_time = time.time()
                # 每小时生成一次报告
                if current_time - last_report_time >= 3600:
                    report = generate_report(self.db)
                    save_report(report)
                    self.logger.info("已生成统计报告")
                    last_report_time = current_time

                time.sleep(60)

            except Exception as e:
                self.logger.error(f"报告生成出错: {e}")
                time.sleep(60)

    def _handle_commands(self):
        """处理交互命令"""
        print("\n" + "=" * 50)
        print("命令列表:")
        print("  status - 显示当前所有IP的状态")
        print("  stats [IP] - 显示统计信息")
        print("  history [IP] - 显示历史记录")
        print("  changes [IP] - 显示状态变化")
        print("  report - 生成并显示报告")
        print("  quit - 退出监控")
        print("=" * 50 + "\n")

        while self.running:
            try:
                cmd = input("输入命令: ").strip().lower()

                if cmd == 'status':
                    self._show_status()
                elif cmd.startswith('stats'):
                    parts = cmd.split()
                    ip = parts[1] if len(parts) > 1 else None
                    self._show_statistics(ip)
                elif cmd.startswith('history'):
                    parts = cmd.split()
                    ip = parts[1] if len(parts) > 1 else None
                    self._show_history(ip)
                elif cmd.startswith('changes'):
                    parts = cmd.split()
                    ip = parts[1] if len(parts) > 1 else None
                    self._show_changes(ip)
                elif cmd == 'report':
                    self._show_report()
                elif cmd == 'quit':
                    self.stop_monitor()
                elif cmd:
                    print("未知命令!")

            except Exception as e:
                print(f"命令处理错误: {e}")

    def _show_status(self):
        """显示当前状态"""
        print("\n" + "=" * 50)
        print("当前 IP 状态")
        print("=" * 50)
        for ip in config.MONITOR_IPS:
            status = self.ip_status.get(ip, "未知")
            print(f"{ip}: {status}")
        print("=" * 50 + "\n")

    def _show_statistics(self, ip_address=None):
        """显示统计信息"""
        print("\n" + "=" * 50)
        if ip_address:
            stats = self.db.get_statistics(ip_address)
            if stats:
                stat = stats[0]
                print(f"IP: {stat[1]}")
                print(f"总检测次数: {stat[2]}")
                print(f"在线次数: {stat[3]}")
                print(f"离线次数: {stat[4]}")
                if stat[2] > 0:
                    print(f"在线率: {(stat[3]/stat[2]*100):.2f}%")
            else:
                print(f"未找到 {ip_address} 的统计信息")
        else:
            stats = self.db.get_statistics()
            for stat in stats:
                print(f"IP: {stat[1]}")
                print(f"  总检测: {stat[2]}, 在线: {stat[3]}, 离线: {stat[4]}")
                if stat[2] > 0:
                    print(f"  在线率: {(stat[3]/stat[2]*100):.2f}%")
        print("=" * 50 + "\n")

    def _show_history(self, ip_address=None):
        """显示历史记录"""
        print("\n" + "=" * 50)
        if not ip_address:
            print("请指定 IP 地址！用法: history 8.8.8.8")
        else:
            history = self.db.get_history(ip_address, limit=20)
            print(f"{ip_address} 的最近 20 条记录:")
            for record in history:
                timestamp, status, response_time, error_msg = record
                if response_time:
                    print(f"{timestamp} - {status} ({response_time:.1f}ms)")
                else:
                    print(f"{timestamp} - {status}")
        print("=" * 50 + "\n")

    def _show_changes(self, ip_address=None):
        """显示状态变化"""
        print("\n" + "=" * 50)
        if not ip_address:
            print("请指定 IP 地址！用法: changes 8.8.8.8")
        else:
            changes = self.db.get_status_changes(ip_address, limit=20)
            print(f"{ip_address} 的最近 20 次状态变化:")
            for change in changes:
                timestamp, old_status, new_status = change
                print(f"{timestamp} - {old_status} -> {new_status}")
        print("=" * 50 + "\n")

    def _show_report(self):
        """显示报告"""
        report = generate_report(self.db)
        print("\n" + report + "\n")

    def stop_monitor(self):
        """停止监控"""
        self.logger.info("正在停止监控...")
        self.running = False

        # 生成最终报告
        report = generate_report(self.db)
        save_report(report)

        self.logger.info("监控已停止")
        print("\n监控程序已停止")


def main():
    """主函数"""
    monitor = IPMonitor()
    monitor.start_monitor()


if __name__ == "__main__":
    main()
