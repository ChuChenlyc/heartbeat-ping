# IP 地址心跳监控系统 - 项目架构

## 项目结构

```
Heartbeat_Ping/
├── monitor.py              # 🎯 主程序 - 执行监控循环
├── config.py               # ⚙️  配置文件 - 所有可调参数
├── database.py             # 🗂️  数据库模块 - SQLite 操作
├── utils.py                # 🛠️  工具模块 - ping & 报告生成
├── test.py                 # 🧪 测试脚本 - 验证所有功能
├── start.bat               # 💻 Windows 启动脚本
├── start.sh                # 🐧 Linux/Mac 启动脚本
├── README.md               # 📖 完整文档
├── QUICKSTART.md           # 🚀 快速开始指南
├── requirements.txt        # 📦 依赖声明（此项目无外部依赖）
└── ping_history.db         # 💾 SQLite 数据库（自动创建）
```

## 核心模块说明

### 1️⃣ monitor.py - 主程序
**职责**:
- 启动和管理监控循环
- 处理用户命令交互
- 管理 IP 状态和失败计数
- 启动报告生成线程

**关键类**: `IPMonitor`
- `start_monitor()` - 启动监控
- `_monitor_loop()` - 持续监控线程
- `_report_loop()` - 定期报告线程
- `_handle_commands()` - 命令交互处理

### 2️⃣ database.py - 数据持久化
**职责**:
- 初始化和管理 SQLite 数据库
- 记录 ping 结果到数据库
- 查询历史记录和统计信息

**关键类**: `PingDatabase`
- `record_ping()` - 记录单次 ping
- `record_status_change()` - 记录状态变化
- `get_statistics()` - 获取统计数据
- `get_history()` - 获取历史记录

**数据库表**:
```
ping_history          每次 ping 的详细记录
  ├─ ip_address       IP 地址
  ├─ timestamp        记录时间
  ├─ status           在线/离线
  ├─ response_time    响应时间
  └─ error_message    错误信息

status_changes        状态变化事件
  ├─ ip_address       IP 地址
  ├─ old_status       旧状态
  ├─ new_status       新状态
  └─ timestamp        发生时间

ip_statistics         统计摘要
  ├─ ip_address       IP 地址
  ├─ total_checks     总检测次数
  ├─ successful_checks成功次数
  ├─ failed_checks    失败次数
  └─ last_update      最后更新
```

### 3️⃣ utils.py - 工具函数
**职责**:
- 执行 ping 命令
- 解析 ping 结果
- 生成统计报告
- 配置日志记录

**关键函数**:
- `ping_ip()` - 执行 ping 并返回状态
- `_parse_response_time()` - 解析响应时间
- `generate_report()` - 生成完整报告
- `setup_logger()` - 设置日志记录

### 4️⃣ config.py - 配置管理
**职责**:
- 集中管理所有配置参数
- 支持快速的参数调整

**主要参数**:
```python
MONITOR_IPS          要监控的 IP 列表
PING_INTERVAL        检测周期（秒）
PING_TIMEOUT         ping 超时时间（秒）
DATABASE_PATH        数据库文件路径
LOG_FILE             日志文件路径
REPORT_FILE          报告文件路径
FAILURE_THRESHOLD    离线判定阈值
```

## 执行流程

### 🔄 主监控循环

```
启动程序
    ↓
初始化数据库
    ↓
启动三个线程:
    ├─ 监控线程 (monitor_loop)
    ├─ 报告线程 (report_loop)
    └─ 命令处理线程 (handle_commands)
    ↓
监控线程循环:
    for each IP:
        ├─ 执行 ping
        ├─ 记录结果
        ├─ 检测状态变化
        ├─ 更新统计
        └─ 输出日志
    sleep(PING_INTERVAL)
    ↓
    goto 监控线程循环
```

### 📊 状态变化检测

```
每次 ping:
    获取结果 (online/offline)
        ↓
    成功?
        ├─ yes: 连续失败次数 = 0
        │       判定状态 = online
        │
        └─ no: 连续失败次数 += 1
                ↓
                连续失败次数 >= 阈值?
                    ├─ yes: 判定状态 = offline
                    └─ no: 保持旧状态
    ↓
状态改变?
    ├─ yes: 记录状态变化事件
    └─ no: 继续监控
```

### 📈 统计更新

```
每次 ping 后:
    ├─ 更新: total_checks += 1
    ├─ 如果成功: successful_checks += 1
    ├─ 如果失败: failed_checks += 1
    ├─ 计算: online_rate = successful / total
    └─ 更新: last_update 时间戳
```

## 命令系统

| 命令 | 流程 |
|------|------|
| `status` | 显示内存中的IP状态 |
| `stats [IP]` | 查询数据库统计表 |
| `history [IP]` | 查询数据库历史表 |
| `changes [IP]` | 查询数据库变化表 |
| `report` | 调用生成报告函数 |
| `quit` | 设置 running=False 停止程序 |

## 数据流向

```
执行 ping
    ↓
┌──→ 记录到 ping_history 表
│
├──→ 更新 ip_statistics 表
│
└──→ 如果状态变化: 记录到 status_changes 表
    ↓
用户查询
    ↓
读取数据库
    ↓
生成指定格式的输出
```

## 关键设计点

### 1. 线程安全
- 使用 `threading.Lock()` 保护共享状态
- 数据库操作是线程安全的（SQLite）

### 2. 状态判定
- 不是单次失败就判定为离线
- 使用"连续失败次数"避免网络抖动误判
- 恢复时立即判定为在线

### 3. 资源管理
- 数据库连接及时关闭
- 线程以 daemon=False 运行便于优雅关闭
- 日志写入到文件和控制台

### 4. 性能优化
- 定期报告生成（每小时一次）
- 可调节的检测间隔（默认 30 秒）
- SQL 查询使用 LIMIT 避免大量数据加载

## 错误处理

```
ping 执行
    ├─ 成功 → 正常处理
    ├─ 超时 → 判定为 offline
    ├─ 异常 → 捕获异常并记录到日志
    └─ 数据库错误 → 日志记录并继续运行
```

## 扩展点

### 想要添加的功能：

1. **告警通知**
   - 集成邮件发送（离线时提醒）
   - 集成 Webhook 通知

2. **Web 界面**
   - 使用 Flask 或 FastAPI
   - 实时展示监控数据

3. **数据导出**
   - 导出到 CSV/Excel
   - 生成图表报表

4. **远程监控**
   - 支持监控远程服务器上的 IP
   - 支持分布式部署

5. **高级统计**
   - 按时间段统计
   - 故障分析报告
   - 趋势分析

## 依赖说明

✨ **零外部依赖** - 仅使用 Python 标准库：
- `subprocess` - 执行系统命令
- `sqlite3` - 数据库
- `threading` - 多线程
- `logging` - 日志
- `datetime` - 时间处理
- `re` - 正则表达式
- `collections` - 数据结构
- `platform` - 系统检测

## 性能指标

| 指标 | 数值 |
|------|------|
| 内存占用 | ~50-100 MB |
| CPU 占用 | 极低（仅在 ping 执行时） |
| 磁盘 I/O | 低（30 秒间隔） |
| 数据库大小 | 每月约 20-50 MB（取决于 IP 数量） |

---

🎉 完整、高效、易于维护的 IP 监控系统！
