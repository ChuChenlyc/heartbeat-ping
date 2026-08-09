#!/usr/bin/env python3
"""
测试脚本 - 验证 IP 监控系统的各个功能
"""

import os
import sqlite3
from datetime import datetime, timedelta
import config
from database import PingDatabase
from utils import generate_report


def test_database():
    """测试数据库功能"""
    print("=" * 60)
    print("测试 1: 数据库初始化")
    print("=" * 60)

    # 清空旧数据库
    if os.path.exists(config.DATABASE_PATH):
        os.remove(config.DATABASE_PATH)

    db = PingDatabase()
    print("✓ 数据库初始化成功\n")

    return db


def test_record_ping(db):
    """测试 ping 记录"""
    print("=" * 60)
    print("测试 2: 记录 ping 结果")
    print("=" * 60)

    test_ips = ["8.8.8.8", "1.1.1.1", "192.168.1.1"]

    # 记录一些测试数据
    for ip in test_ips:
        for i in range(10):
            if i % 3 == 0:
                db.record_ping(ip, 'offline', None, "Timeout")
            else:
                db.record_ping(ip, 'online', 10 + i, None)

    print(f"✓ 已记录 {len(test_ips) * 10} 条 ping 记录\n")


def test_status_changes(db):
    """测试状态变化记录"""
    print("=" * 60)
    print("测试 3: 记录状态变化")
    print("=" * 60)

    test_ip = "8.8.8.8"

    db.record_status_change(test_ip, 'online', 'offline')
    db.record_status_change(test_ip, 'offline', 'online')

    changes = db.get_status_changes(test_ip)
    print(f"✓ 已记录 {len(changes)} 次状态变化")
    print(f"  最近的变化: {changes[0]}\n")


def test_statistics(db):
    """测试统计功能"""
    print("=" * 60)
    print("测试 4: 统计信息")
    print("=" * 60)

    stats = db.get_statistics()

    for stat in stats:
        ip_address = stat[1]
        total = stat[2]
        success = stat[3]
        failed = stat[4]

        if total > 0:
            rate = (success / total) * 100
        else:
            rate = 0

        print(f"IP: {ip_address}")
        print(f"  总检测: {total}, 在线: {success}, 离线: {failed}")
        print(f"  在线率: {rate:.2f}%\n")


def test_history(db):
    """测试历史记录"""
    print("=" * 60)
    print("测试 5: 历史记录查询")
    print("=" * 60)

    ip = "8.8.8.8"
    history = db.get_history(ip, limit=5)

    print(f"{ip} 的最近 {len(history)} 条记录:")
    for record in history:
        timestamp, status, response_time, error_msg = record
        if response_time:
            print(f"  {timestamp} - {status} ({response_time:.1f}ms)")
        else:
            print(f"  {timestamp} - {status} ({error_msg})")
    print()


def test_report_generation(db):
    """测试报告生成"""
    print("=" * 60)
    print("测试 6: 报告生成")
    print("=" * 60)

    report = generate_report(db)
    print(report)


def run_all_tests():
    """运行所有测试"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "IP 地址监控系统 - 功能测试" + " " * 20 + "║")
    print("╚" + "=" * 58 + "╝\n")

    try:
        db = test_database()
        test_record_ping(db)
        test_status_changes(db)
        test_statistics(db)
        test_history(db)
        test_report_generation(db)

        print("=" * 60)
        print("测试 7: 文件生成")
        print("=" * 60)
        print(f"✓ ping_history.db 已创建")
        print(f"✓ 数据库位置: {os.path.abspath(config.DATABASE_PATH)}\n")

        print("╔" + "=" * 58 + "╗")
        print("║" + " " * 18 + "✓ 所有测试通过！" + " " * 25 + "║")
        print("╚" + "=" * 58 + "╝\n")

        print("后续步骤:")
        print("1. 编辑 config.py 配置要监控的 IP 地址")
        print("2. 运行 python monitor.py 启动监控")
        print("3. 输入 'help' 查看可用命令\n")

    except Exception as e:
        print(f"\n❌ 测试失败: {e}\n")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_all_tests()
