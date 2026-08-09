#!/bin/bash
# IP 地址监控系统启动脚本（Linux/Mac）

echo "========================================"
echo "  IP 地址心跳监控系统 v1.0"
echo "========================================"
echo ""
echo "正在启动监控程序..."
echo ""

# 检查 Python 是否安装
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未检测到 Python 3 环境"
    echo "请先安装 Python 3.6 或更高版本"
    echo "Ubuntu/Debian: sudo apt-get install python3"
    echo "macOS: brew install python3"
    exit 1
fi

# 检查 ping 权限
if ! command -v ping &> /dev/null; then
    echo "[错误] 未找到 ping 命令"
    exit 1
fi

# 启动监控程序
python3 monitor.py

read -p "按 Enter 键退出..."
