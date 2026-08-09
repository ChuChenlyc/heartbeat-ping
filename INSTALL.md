# 安装与配置指南

## 🎯 系统要求

- **Python**: 3.6 或更高版本
- **操作系统**: Windows / Linux / macOS
- **磁盘空间**: 最少 100 MB
- **网络**: 能够执行 ping 命令

## 📦 安装步骤

### 第 1 步: 验证 Python 环境

```bash
# 检查 Python 是否安装
python --version

# 或 Linux/Mac
python3 --version
```

✅ 需要 Python 3.6+

### 第 2 步: 下载项目

选择下列方式之一：

**方式 A: Clone Repository**
```bash
git clone <repository-url>
cd Heartbeat_Ping
```

**方式 B: 下载 ZIP 文件**
```
1. 下载 ZIP
2. 解压到本地目录
3. cd Heartbeat_Ping
```

### 第 3 步: 配置监控的 IP 地址

编辑 `config.py`:

```python
# 要监控的 IP 地址列表
MONITOR_IPS = [
    "8.8.8.8",           # Google DNS
    "1.1.1.1",           # Cloudflare DNS
    "192.168.1.1",       # 本地网关（修改为你的）
]

# 其他配置项
PING_INTERVAL = 30      # 检测间隔（秒）
PING_TIMEOUT = 4        # 超时时间（秒）
FAILURE_THRESHOLD = 3   # 离线判定次数
```

## 🚀 运行方式

### 方式 1: 命令行版（推荐首先尝试）

**Windows**:
```bash
# 直接运行
python monitor.py

# 或双击 start.bat
```

**Linux/macOS**:
```bash
# 直接运行
python3 monitor.py

# 或使用脚本
bash start.sh
```

### 方式 2: Web GUI 版（推荐日常使用）

**安装依赖** (首次运行自动安装):
```bash
python run_gui.py
```

或手动安装:
```bash
pip install streamlit plotly pandas
```

**启动 GUI**:

Windows:
```bash
# 双击或运行
start_gui.bat

# 或命令行
python run_gui.py
```

Linux/macOS:
```bash
# 运行脚本
bash start_gui.sh

# 或直接运行
python3 run_gui.py
```

**访问界面**:
```
浏览器打开: http://localhost:8501
```

## 📋 配置详解

### config.py 参数说明

```python
# 监控的 IP 地址列表
MONITOR_IPS = [
    "8.8.8.8",           # 示例 1: Google DNS
    "1.1.1.1",           # 示例 2: Cloudflare DNS
    "192.168.1.1",       # 示例 3: 本地网关
]

# 检测间隔（秒）- 越小越实时，越大越省资源
PING_INTERVAL = 30
# 推荐值:
#   - 30 秒: 平衡实时性和资源
#   - 60 秒: 监控重要设备时
#   - 5 秒: 调试时实时检查

# ping 超时时间（秒）
PING_TIMEOUT = 4
# 推荐值:
#   - 2: 本地网络
#   - 4: 互联网 (默认)
#   - 5: 国际连接

# 数据文件路径
DATABASE_PATH = "ping_history.db"      # SQLite 数据库
LOG_FILE = "ping_monitor.log"          # 运行日志
REPORT_FILE = "ping_report.txt"        # 生成报告

# 连续失败多少次才判定为离线
FAILURE_THRESHOLD = 3
# 推荐值:
#   - 2: 快速发现故障
#   - 3: 平衡（默认）
#   - 5: 容忍网络抖动
```

## 🎨 个性化配置

### 监控企业内网

```python
MONITOR_IPS = [
    "10.0.0.1",         # 核心交换机
    "10.0.1.1",         # 部门网关
    "10.0.1.5",         # DNS 服务器
    "192.168.1.100",    # 打印机
]

PING_INTERVAL = 60      # 1 分钟检测一次
FAILURE_THRESHOLD = 5   # 容忍网络抖动
```

### 监控云服务

```python
MONITOR_IPS = [
    "8.8.8.8",
    "1.1.1.1",
    "208.67.222.222",
]

PING_INTERVAL = 30      # 标准间隔
PING_TIMEOUT = 5        # 国际线路可能慢
```

### 高频监控（调试用）

```python
MONITOR_IPS = ["8.8.8.8"]

PING_INTERVAL = 5       # 5 秒检测一次
FAILURE_THRESHOLD = 1   # 立即判定
```

## ✅ 测试安装

### 测试命令行版

```bash
# 1. 运行测试脚本
python test.py

# 输出示例:
# ✓ 数据库初始化成功
# ✓ 已记录 30 条 ping 记录
# ✓ 所有测试通过！
```

### 测试 GUI 版

```bash
# 1. 启动监控程序（采集数据）
python monitor.py

# 2. 新开终端，启动 GUI
python run_gui.py

# 3. 浏览器自动打开 http://localhost:8501
```

## 🔧 故障排除

### 问题 1: "Python 不是内部命令"

**原因**: Python 未正确安装或不在 PATH 中

**解决**:
```bash
# 检查 Python 路径
where python          # Windows
which python3         # Linux/Mac

# 如果没找到，重新安装 Python
# https://www.python.org/downloads/
```

### 问题 2: "ModuleNotFoundError"

**原因**: 缺少 GUI 依赖

**解决**:
```bash
# 方式 1: 自动安装（推荐）
python run_gui.py

# 方式 2: 手动安装
pip install streamlit plotly pandas -i https://pypi.tsinghua.edu.cn/simple
```

### 问题 3: Ping 命令不工作

**原因**: 网络不通或防火墙阻止

**解决**:
```bash
# 1. 测试网络
ping 8.8.8.8

# 2. Windows 以管理员身份运行
# 右键 start.bat → 以管理员身份运行

# 3. Linux 可能需要权限
sudo python monitor.py
```

### 问题 4: GUI 浏览器无法打开

**原因**: 浏览器配置问题

**解决**:
```bash
# 手动访问
http://localhost:8501

# 如果仍无法访问，尝试其他浏览器或：
streamlit run gui.py --server.port 8502
# 访问 http://localhost:8502
```

### 问题 5: 数据库被锁定

**原因**: 多个程序同时访问

**解决**:
```bash
# 1. 关闭所有 Python 进程
taskkill /F /IM python.exe    # Windows

# 2. 删除数据库重新开始
rm ping_history.db

# 3. 重新启动程序
python monitor.py
```

## 🚀 高级配置

### 后台运行（Linux/Mac）

```bash
# 使用 nohup
nohup python monitor.py > monitor.log 2>&1 &

# 使用 screen
screen -S monitor -d -m python monitor.py

# 查看进程
ps aux | grep monitor.py
```

### 后台运行（Windows）

```bash
# 方式 1: 创建计划任务
# 控制面板 → 任务计划程序 → 创建基本任务

# 方式 2: 使用 VBScript（无窗口）
' 新建 monitor_bg.vbs
Set objShell = CreateObject("WScript.Shell")
objShell.Run "python monitor.py", 0, True
' 双击运行
```

### 定时报告生成

```bash
# Linux: 添加到 crontab
# 每天 18:00 生成报告
0 18 * * * cd /path/to/Heartbeat_Ping && python monitor.py << EOF
report
quit
EOF
```

### 监控多个位置的设备

```bash
# 创建多个配置文件
# config_office.py
MONITOR_IPS = ["10.0.0.1", "10.0.1.1"]

# config_home.py
MONITOR_IPS = ["192.168.1.1"]

# 分别启动
export PYTHONPATH=.:$PYTHONPATH
python -c "import config_office as config; from monitor import *"
```

## 📊 数据备份

### 备份数据库

```bash
# Windows
copy ping_history.db ping_history_backup.db

# Linux/Mac
cp ping_history.db ping_history_backup.db
```

### 导出为 CSV

```bash
sqlite3 ping_history.db
.mode csv
.output ping_data.csv
SELECT * FROM ping_history;
.quit
```

### 定期清理旧数据

```sql
-- 删除 30 天前的数据
DELETE FROM ping_history
WHERE timestamp < datetime('now', '-30 days');

-- 优化数据库
VACUUM;
```

## 🔐 安全建议

如果在网络中部署：

1. **限制访问**
   ```
   只在本地访问 (127.0.0.1)
   或使用防火墙限制 IP 段
   ```

2. **使用代理**
   ```
   Nginx 反向代理
   + 添加身份验证
   ```

3. **数据保护**
   ```
   定期备份数据库
   限制数据库文件权限
   ```

## 📈 性能优化

### 如果 CPU 占用过高

```python
# config.py
PING_INTERVAL = 120     # 改为 2 分钟
```

### 如果内存占用过高

```python
# config.py
# 减少监控的 IP 数量
MONITOR_IPS = ["8.8.8.8"]

# 或定期清理旧数据
```

### 如果磁盘写入频繁

```python
# config.py
# 使用更大的日志轮转
LOG_FILE = "ping_monitor.log"
# 每个月清理一次日志
```

## 📞 获取帮助

遇到问题？按顺序尝试：

1. ✅ 查看 `README.md` 了解基本功能
2. ✅ 查看 `QUICKSTART.md` 快速开始
3. ✅ 查看 `GUI_GUIDE.md` GUI 详细说明
4. ✅ 检查 `ping_monitor.log` 查看错误日志
5. ✅ 运行 `python test.py` 验证安装

## 🎓 学习资源

- Python 官方文档: https://docs.python.org/
- SQLite 教程: https://www.sqlite.org/docs.html
- Streamlit 文档: https://docs.streamlit.io/
- Plotly 图表: https://plotly.com/python/

---

✨ 安装完成！现在可以开始使用 IP 监控系统了！
