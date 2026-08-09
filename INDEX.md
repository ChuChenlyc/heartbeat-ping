# IP 地址心跳监控系统 - 项目总览

## 📦 完整项目结构

```
Heartbeat_Ping/
├── 🎯 核心程序
│   ├── monitor.py              主监控程序（命令行版）
│   ├── gui.py                  Web GUI 程序（Streamlit）
│   │
│   ├── config.py               配置文件（修改 IP 和参数）
│   ├── database.py             数据库操作模块
│   └── utils.py                工具函数模块
│
├── 🚀 启动脚本
│   ├── start.bat               命令行版启动（Windows）
│   ├── start.sh                命令行版启动（Linux/Mac）
│   ├── start_gui.bat           GUI 版启动（Windows）
│   └── start_gui.sh            GUI 版启动（Linux/Mac）
│   └── run_gui.py              GUI 启动器（自动安装依赖）
│
├── 🧪 测试文件
│   └── test.py                 功能测试脚本
│
├── 📚 文档
│   ├── README.md               项目简介
│   ├── QUICKSTART.md           快速开始（5分钟上手）
│   ├── INSTALL.md              详细安装指南 ✨ 新增
│   ├── GUI_GUIDE.md            GUI 使用指南 ✨ 新增
│   ├── USAGE_GUIDE.md          完整使用指南 ✨ 新增
│   ├── ARCHITECTURE.md         技术架构文档
│   └── EXAMPLES.md             使用示例
│
├── ⚙️  配置目录
│   └── .streamlit/
│       └── config.toml         Streamlit 配置
│
├── 📦 依赖
│   └── requirements.txt        项目依赖列表
│
└── 💾 运行时文件（自动生成）
    ├── ping_history.db         SQLite 数据库
    ├── ping_monitor.log        运行日志
    ├── ping_report.txt         生成的报告
    └── __pycache__/            Python 缓存
```

## 🎯 快速导航

| 我想... | 去看... |
|--------|--------|
| **快速开始** | 📖 [QUICKSTART.md](QUICKSTART.md) |
| **详细安装** | 📖 [INSTALL.md](INSTALL.md) |
| **使用 GUI** | 📖 [GUI_GUIDE.md](GUI_GUIDE.md) |
| **完整对比** | 📖 [USAGE_GUIDE.md](USAGE_GUIDE.md) |
| **了解架构** | 📖 [ARCHITECTURE.md](ARCHITECTURE.md) |
| **看示例** | 📖 [EXAMPLES.md](EXAMPLES.md) |

## 🚀 两步启动

### 🔧 第一步：配置 IP

编辑 `config.py`：
```python
MONITOR_IPS = [
    "8.8.8.8",        # 要监控的 IP
    "1.1.1.1",
    "192.168.1.1",    # 修改为你的 IP
]
```

### 🎬 第二步：选择启动方式

**方式 A: 命令行版**（轻量级）
```bash
python monitor.py
```

**方式 B: Web GUI 版**（现代化界面）✨ 推荐
```bash
# Windows
start_gui.bat

# Linux/Mac
bash start_gui.sh
```

## 📊 功能速查

### ✅ 命令行版功能
```
status          查看所有 IP 状态
stats [IP]      查看统计信息
history [IP]    查看历史记录
changes [IP]    查看状态变化
report          生成完整报告
quit            退出程序
```

### ✨ GUI 版功能（新增）

**4 个强大的分析模块**：

| 模块 | 功能 |
|------|------|
| 🏠 实时监控 | 彩色卡片实时显示所有 IP 状态 |
| 📊 统计分析 | 表格、柱状图、饼形图、KPI 卡片 |
| 📈 历史趋势 | 响应时间曲线、性能分析、时间序列 |
| ⚡ 事件日志 | 状态变化、事件统计、时间追踪 |

## 🎨 界面预览

### GUI 主界面
```
┌──────────────────────────────────────────────┐
│           📡 IP 地址心跳监控系统              │
├──────────────────────────────────────────────┤
│  ⚙️ 系统控制     │  🏠  📊  📈  ⚡           │
│  ├ 刷新间隔      │                          │
│  │ 📊 快速统计   │  实时监控面板            │
│  └ ℹ️ 信息       │  ┌─────┐  ┌─────┐       │
│                  │  │8.8  │  │1.1  │       │
│                  │  │🟢在│  │🟢在│       │
│                  │  │98.5%│  │100% │       │
│                  │  └─────┘  └─────┘       │
└──────────────────────────────────────────────┘
```

## 📈 功能对比

| 功能 | CLI 版 | GUI 版 |
|------|-------|-------|
| 实时状态 | ✓ | ✓✓✓ (彩色卡片) |
| 数据分析 | ✓ | ✓✓✓ (交互图表) |
| 历史记录 | ✓ | ✓✓ (完整列表) |
| 自动刷新 | ✗ | ✓✓✓ |
| 可视化 | 文本表格 | 丰富图表 |
| 学习难度 | 中 | 低 ✨ |

## 💡 典型用途

### 📍 网络运维
```
监控公司网关、DNS、主要服务器
目标: 保证 99.9% 可用性
```

### 🌐 云服务监控
```
监控多个 DNS/CDN 节点
目标: 快速发现服务故障
```

### 🏠 家庭网络
```
监控路由器、NAS、摄像头
目标: 追踪网络问题
```

### 🔍 故障排查
```
快速定位网络故障发生时间
分析故障模式和规律
```

## 📊 数据流

```
监控程序 (monitor.py)        GUI 程序 (gui.py)
    ↓                            ↓
执行 Ping                    读取数据库
    ↓                            ↓
    └──→ 数据库 ←──────────────┘
         (ping_history.db)
         ├─ ping_history
         ├─ status_changes
         └─ ip_statistics
```

## 🔄 工作流程

```
启动 monitor.py
    ↓
每隔 30 秒执行一次：
├─ Ping 每个 IP
├─ 记录结果
├─ 检测状态变化
├─ 更新统计数据
└─ 输出日志

同时启动 GUI
    ↓
实时读取数据库
    ↓
生成：
├─ 实时状态面板
├─ 统计分析图表
├─ 历史趋势曲线
└─ 事件日志列表

用户交互
    ↓
├─ 命令行：输入命令查询
└─ GUI：点击查看或调整参数
```

## 🎓 学习路径

### 初级（了解基础）
1. 阅读 [QUICKSTART.md](QUICKSTART.md) - 5分钟
2. 运行 `python test.py` - 验证安装
3. 启动 GUI 浏览基本功能 - 10分钟

### 中级（深入学习）
1. 阅读 [USAGE_GUIDE.md](USAGE_GUIDE.md) - 20分钟
2. 修改 `config.py` 配置多个 IP
3. 在 GUI 中分析历史数据

### 高级（自定义开发）
1. 阅读 [ARCHITECTURE.md](ARCHITECTURE.md) - 30分钟
2. 理解模块结构和数据流
3. 添加自己的功能或集成

## 🛠️ 快速配置模板

### 模板 1: 基础监控
```python
MONITOR_IPS = ["8.8.8.8", "1.1.1.1"]
PING_INTERVAL = 30
```

### 模板 2: 企业内网
```python
MONITOR_IPS = ["10.0.0.1", "10.0.1.5", "192.168.1.100"]
PING_INTERVAL = 60
FAILURE_THRESHOLD = 5
```

### 模板 3: 边缘计算
```python
MONITOR_IPS = ["192.168.1.101", "192.168.1.102"]
PING_INTERVAL = 120
```

### 模板 4: 调试模式
```python
MONITOR_IPS = ["8.8.8.8"]
PING_INTERVAL = 5
FAILURE_THRESHOLD = 1
```

## 🆘 快速问题解决

| 问题 | 解决方案 |
|------|---------|
| 没有数据显示 | 运行 `python monitor.py` 采集数据 |
| GUI 打开很慢 | 减少历史记录的查询范围 |
| Python 命令不存在 | 检查 Python 安装路径 |
| 依赖缺失 | 运行 `pip install streamlit plotly pandas` |
| Ping 超时 | 检查网络连接和防火墙设置 |

## 📞 技术支持

1. **查看日志**: `ping_monitor.log`
2. **运行测试**: `python test.py`
3. **查看文档**: 对应的 `.md` 文件
4. **直接查询数据库**: `sqlite3 ping_history.db`

## 🌟 项目亮点

✨ **零依赖核心版本** - 命令行版无需额外安装
✨ **现代化 GUI** - 基于 Streamlit 的华丽界面
✨ **完整持久化** - SQLite 数据库长期保存数据
✨ **智能状态判定** - 避免网络抖动误判
✨ **丰富的可视化** - 交互式图表和分析
✨ **跨平台支持** - Windows/Linux/Mac
✨ **详细的文档** - 包括快速开始到高级配置
✨ **实用的示例** - 多种使用场景

## 🎯 下一步

1. ✅ 修改 `config.py` 配置你的 IP
2. ✅ 选择启动方式（CLI 或 GUI）
3. ✅ 开始监控网络设备
4. ✅ 查看数据和生成报告

---

**现在就开始吧！** 🚀

选择阅读：
- 快速上手 → [QUICKSTART.md](QUICKSTART.md)
- 详细安装 → [INSTALL.md](INSTALL.md)
- GUI 指南 → [GUI_GUIDE.md](GUI_GUIDE.md)
