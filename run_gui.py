#!/usr/bin/env python3
"""
启动脚本 - 安装依赖并运行 Streamlit GUI
"""

import subprocess
import sys
import os


def install_dependencies():
    """安装所需的依赖"""
    print("=" * 60)
    print("检查并安装依赖...")
    print("=" * 60)

    packages = ['streamlit', 'plotly', 'pandas']

    for package in packages:
        try:
            __import__(package)
            print(f"✓ {package} 已安装")
        except ImportError:
            print(f"⚙️ 正在安装 {package}...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
            print(f"✓ {package} 安装成功")

    print("=" * 60)


def run_streamlit():
    """运行 Streamlit 应用"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 15 + "🚀 启动 IP 监控系统 Web 界面" + " " * 15 + "║")
    print("╚" + "=" * 58 + "╝\n")

    print("⏳ 启动 Streamlit 应用...")
    print("📱 浏览器将自动打开: http://localhost:8501")
    print("按 Ctrl+C 停止运行\n")

    # 获取脚本目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    gui_file = os.path.join(script_dir, 'gui.py')

    # 运行 Streamlit
    subprocess.run([sys.executable, '-m', 'streamlit', 'run', gui_file, '--logger.level=info'])


if __name__ == "__main__":
    try:
        install_dependencies()
        run_streamlit()
    except KeyboardInterrupt:
        print("\n\n👋 应用已停止")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        sys.exit(1)
