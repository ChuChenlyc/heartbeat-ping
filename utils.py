import subprocess
import platform
import logging
from datetime import datetime
import config


def setup_logger(log_file=config.LOG_FILE):
    """设置日志记录"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)


def ping_ip(ip_address, timeout=config.PING_TIMEOUT):
    """
    Ping指定的IP地址
    返回: (status, response_time, error_message)
    status: 'online' 或 'offline'
    response_time: 响应时间（毫秒）或 None
    error_message: 错误信息或 None
    """
    try:
        # Windows系统使用 -n 参数，Unix系统使用 -c 参数
        param = '-n' if platform.system().lower() == 'windows' else '-c'

        # 执行ping命令
        result = subprocess.run(
            ['ping', param, '1', '-w', str(int(timeout * 1000)), ip_address],
            capture_output=True,
            timeout=timeout + 1,
            text=True
        )

        if result.returncode == 0:
            # 解析响应时间
            response_time = _parse_response_time(result.stdout)
            return 'online', response_time, None
        else:
            return 'offline', None, "Ping request timed out or host unreachable"

    except subprocess.TimeoutExpired:
        return 'offline', None, "Ping command timeout"
    except Exception as e:
        return 'offline', None, str(e)


def _parse_response_time(ping_output):
    """
    从ping输出中解析响应时间（毫秒）
    """
    try:
        if platform.system().lower() == 'windows':
            # Windows格式: time=32ms
            import re
            match = re.search(r'time=(\d+)ms', ping_output)
            if match:
                return float(match.group(1))
        else:
            # Unix格式: time=32.1 ms
            import re
            match = re.search(r'time=([0-9.]+)\s*ms', ping_output)
            if match:
                return float(match.group(1))
    except:
        pass

    return None


def generate_report(db):
    """生成统计报告"""
    from database import PingDatabase

    stats = db.get_statistics()

    if not stats:
        return "暂无数据\n"

    report = []
    report.append("=" * 60)
    report.append(f"IP 地址监控统计报告")
    report.append(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("=" * 60)
    report.append("")

    for stat in stats:
        ip_address = stat[1]
        total_checks = stat[2]
        successful_checks = stat[3]
        failed_checks = stat[4]

        if total_checks > 0:
            success_rate = (successful_checks / total_checks) * 100
        else:
            success_rate = 0

        report.append(f"IP 地址: {ip_address}")
        report.append(f"  总检测次数: {total_checks}")
        report.append(f"  在线次数: {successful_checks}")
        report.append(f"  离线次数: {failed_checks}")
        report.append(f"  在线率: {success_rate:.2f}%")

        # 获取最新状态
        latest_status = db.get_latest_status(ip_address)
        report.append(f"  当前状态: {latest_status}")

        # 获取最近的状态变化
        changes = db.get_status_changes(ip_address, limit=5)
        if changes:
            report.append(f"  最近状态变化:")
            for change in changes:
                timestamp, old_status, new_status = change
                report.append(f"    {timestamp}: {old_status} -> {new_status}")

        report.append("")

    report.append("=" * 60)

    return "\n".join(report)


def save_report(report, report_file=config.REPORT_FILE):
    """保存报告到文件"""
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report)
