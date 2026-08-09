import sqlite3
from datetime import datetime
from pathlib import Path
import config


class PingDatabase:
    """数据库操作类，管理ping历史记录"""

    def __init__(self, db_path=config.DATABASE_PATH):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """初始化数据库表"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # 创建ping历史表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ping_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ip_address TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                status TEXT NOT NULL,
                response_time REAL,
                error_message TEXT
            )
        ''')

        # 创建状态变化表（用于记录上线/下线事件）
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS status_changes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ip_address TEXT NOT NULL,
                old_status TEXT,
                new_status TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # 创建统计汇总表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ip_statistics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ip_address TEXT NOT NULL UNIQUE,
                total_checks INTEGER DEFAULT 0,
                successful_checks INTEGER DEFAULT 0,
                failed_checks INTEGER DEFAULT 0,
                last_update DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        conn.commit()
        conn.close()

    def record_ping(self, ip_address, status, response_time=None, error_message=None):
        """记录单次ping结果"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO ping_history
            (ip_address, status, response_time, error_message)
            VALUES (?, ?, ?, ?)
        ''', (ip_address, status, response_time, error_message))

        # 更新统计信息
        cursor.execute('''
            INSERT INTO ip_statistics (ip_address, total_checks, successful_checks, failed_checks)
            VALUES (?, 1, ?, ?)
            ON CONFLICT(ip_address) DO UPDATE SET
                total_checks = total_checks + 1,
                successful_checks = CASE WHEN ? = 'online' THEN successful_checks + 1 ELSE successful_checks END,
                failed_checks = CASE WHEN ? = 'offline' THEN failed_checks + 1 ELSE failed_checks END,
                last_update = CURRENT_TIMESTAMP
        ''', (ip_address, 1 if status == 'online' else 0, 0 if status == 'online' else 1, status, status))

        conn.commit()
        conn.close()

    def record_status_change(self, ip_address, old_status, new_status):
        """记录状态变化事件"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO status_changes
            (ip_address, old_status, new_status)
            VALUES (?, ?, ?)
        ''', (ip_address, old_status, new_status))

        conn.commit()
        conn.close()

    def get_latest_status(self, ip_address):
        """获取IP的最新状态"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT status FROM ping_history
            WHERE ip_address = ?
            ORDER BY timestamp DESC LIMIT 1
        ''', (ip_address,))

        result = cursor.fetchone()
        conn.close()

        return result[0] if result else None

    def get_statistics(self, ip_address=None):
        """获取统计信息"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        if ip_address:
            cursor.execute('''
                SELECT * FROM ip_statistics WHERE ip_address = ?
            ''', (ip_address,))
        else:
            cursor.execute('SELECT * FROM ip_statistics')

        results = cursor.fetchall()
        conn.close()

        return results

    def get_history(self, ip_address, limit=100):
        """获取ping历史记录"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT timestamp, status, response_time, error_message
            FROM ping_history
            WHERE ip_address = ?
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (ip_address, limit))

        results = cursor.fetchall()
        conn.close()

        return results

    def get_status_changes(self, ip_address, limit=50):
        """获取状态变化历史"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT timestamp, old_status, new_status
            FROM status_changes
            WHERE ip_address = ?
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (ip_address, limit))

        results = cursor.fetchall()
        conn.close()

        return results
