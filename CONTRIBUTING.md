# 贡献指南

感谢你对 Heartbeat Ping 的关注！本文档说明如何参与本项目。

## 开发环境

- Python 3.6 或更高版本
- 系统需提供 `ping` 命令（Windows、Linux、macOS 均可）

### 安装依赖

命令行版本无需第三方依赖。如需使用 Streamlit Web 界面，请安装可选依赖：

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Windows 用户请使用对应的虚拟环境激活命令。

## 运行测试

项目包含基础测试脚本：

```bash
python test.py
```

请在提交变更前运行测试，确保现有功能未被破坏。

## 代码风格

- 保持与现有代码风格一致
- 函数和类需有简明注释
- 避免提交本地运行数据，例如 `ping_history.db`、`ping_monitor.log`、`ping_report.txt`

## 提交 Pull Request

1. Fork 本仓库并创建新分支：
   ```bash
   git checkout -b fix/your-feature
   ```
2. 完成修改并提交清晰的 commit message。
3. 在 PR 中说明变更目的、测试方式及相关 issue。
4. 等待维护者 review。

## 报告问题

请通过 GitHub Issues 提交 bug 报告或功能建议，并包含：
- 复现步骤
- 期望行为与实际行为
- 系统环境信息

## 安全漏洞

请勿在公开 Issue 中披露安全漏洞。如发现安全问题，请通过 GitHub Security Advisory 或直接联系仓库维护者私下报告。

## 行为准则

请保持友善与尊重，避免攻击性言论。
