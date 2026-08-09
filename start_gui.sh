#!/bin/bash
# 启动 Streamlit Web GUI（Linux/Mac）

echo "========================================"
echo "  IP 地址监控系统 - Web GUI"
echo "========================================"
echo ""

# 检查 Python 是否安装
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未检测到 Python 3 环境"
    echo "请先安装 Python 3.6 或更高版本"
    exit 1
fi

echo "正在启动 Web 界面..."
echo ""

# 运行启动脚本
python3 run_gui.py
