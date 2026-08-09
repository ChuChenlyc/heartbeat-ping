# Heartbeat Ping

一个轻量的 IP 心跳监控工具：持续检测多个 IP 地址的在线状态，把结果保存到 SQLite，并提供命令行和 Streamlit 可视化界面。

## 功能

- 同时监控多个 IPv4/IPv6 地址
- 记录在线状态、响应时间和状态变化事件
- 使用 SQLite 保存历史数据，不依赖外部数据库
- 支持连续失败阈值、定时报告和统计分析
- 提供命令行监控程序和 Streamlit Web 界面
- 支持 Windows、Linux 和 macOS（需要系统提供 `ping` 命令）

## 快速开始

### 1. 创建环境并安装依赖

Python 命令行版本不需要第三方依赖；如果使用 Web 界面，请安装 `requirements.txt` 中的依赖：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Linux/macOS：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 2. 配置监控地址

编辑 `config.py` 中的 `MONITOR_IPS`，替换为要监控的地址。例如：

```python
MONITOR_IPS = [
    "8.8.8.8",
    "1.1.1.1",
    "192.168.1.1",
]
```

请将示例地址替换成你自己的目标，不要把内网地址、公司地址或真实监控记录提交到公开仓库。

### 3. 启动监控

命令行模式：

```bash
python monitor.py
```

Web 界面：

```bash
python run_gui.py
```

浏览器打开 `http://localhost:8501`，即可查看实时状态、历史趋势、响应时间和状态变化事件。

## 数据文件

程序运行后会在项目目录生成 `ping_history.db` 和日志文件。这些文件只属于本机运行数据，已被 `.gitignore` 排除，不应提交到 GitHub。

## 项目结构

```text
heartbeat-ping/
├── monitor.py          # 命令行监控入口
├── gui.py              # Streamlit 可视化界面
├── run_gui.py          # GUI 启动脚本
├── database.py         # SQLite 存储和统计
├── config.py           # 监控参数
├── utils.py            # 通用工具
├── test.py             # 基础测试脚本
└── docs/               # 设计、安装和使用说明
```

## 注意事项

- 这是基于 ICMP `ping` 的可用性监控，不等同于完整的服务健康检查。
- 某些主机或网络会禁用 ICMP，因此“无法 ping 通”不一定代表服务不可用。
- 监控大量地址时，请适当增大检测间隔，避免对网络造成不必要的压力。

## 许可证

本项目采用 [MIT License](LICENSE)。
