@echo off
REM IP 地址监控系统启动脚本（Windows）
REM 需要在 Python 安装目录下执行

title IP Address Heartbeat Monitor
echo.
echo ========================================
echo   IP 地址心跳监控系统 v1.0
echo ========================================
echo.
echo 正在启动监控程序...
echo.

REM 检查 Python 是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未检测到 Python 环境
    echo 请先安装 Python 3.6 或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 检查是否以管理员身份运行
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo [警告] 未以管理员身份运行
    echo 某些系统上 ping 命令可能需要管理员权限
    echo 建议以管理员身份运行此脚本
    echo.
)

REM 启动监控程序
python monitor.py

pause
