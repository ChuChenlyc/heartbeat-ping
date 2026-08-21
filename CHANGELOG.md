# Changelog

本项目的重要变更记录。格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，并遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [Unreleased]

### 新增
- 初始版本：IP 心跳监控工具，支持同时监控多个 IPv4/IPv6 地址。
- 基于 SQLite 的历史数据存储，记录在线状态、响应时间和状态变化事件。
- 命令行监控入口 `monitor.py`。
- Streamlit Web 可视化界面 `gui.py` 与启动脚本 `run_gui.py`。
- 连续失败阈值、定时统计报告与状态变化事件记录。
- 支持 Windows、Linux 和 macOS（依赖系统 `ping` 命令）。
- 基础测试脚本 `test.py`。
- MIT 许可证与中文 README 说明。

### 变更
- 无。

### 修复
- 无。

## 版本说明

- 项目尚未发布正式版本，当前所有内容均处于 `Unreleased` 阶段。
- 后续发布版本时，请将对应条目从 `[Unreleased]` 移动到新的版本号小节，并标注发布日期。
