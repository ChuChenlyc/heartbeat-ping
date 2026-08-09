# 配置文件

# 要监控的IP地址列表
MONITOR_IPS = [
    "10.173.219.140",           # Google DNS
    "1.1.1.1",           # Cloudflare DNS
    "192.168.1.1",       # 本地网关示例
]

# ping周期（秒）
PING_INTERVAL = 30

# 超时时间（秒）
PING_TIMEOUT = 4

# 数据库路径
DATABASE_PATH = "ping_history.db"

# 日志文件路径
LOG_FILE = "ping_monitor.log"

# 统计报告输出路径
REPORT_FILE = "ping_report.txt"

# 连续失败多少次才判定为下线
FAILURE_THRESHOLD = 3
