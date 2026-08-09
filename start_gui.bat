@echo off
REM 启动 Streamlit Web GUI（Windows）
REM 自动安装依赖并启动应用

title IP Address Monitor - Web GUI
echo.
echo ========================================
echo   IP 地址监控系统 - Web GUI
echo ========================================
echo.

REM 检查 Python 是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未检测到 Python 环境
    echo 请先安装 Python 3.6 或更高版本
    pause
    exit /b 1
)

echo 正在启动 Web 界面...
echo.

REM 运行启动脚本
python run_gui.py

pause
