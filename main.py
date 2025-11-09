#!/usr/bin/env python3
"""
TIKTOK DOWNLOADER PRO - AI ENHANCED
Project Structure: Modular & Maintainable
"""
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Kiểm tra và cài đặt dependencies
from utils.helpers import install_package

required_packages = ["colorama", "tqdm", "requests", "yt-dlp"]
print("🔄 Đang kiểm tra thư viện...")

for package in required_packages:
    if not install_package(package):
        print(f"❌ Không thể cài đặt {package}")
        sys.exit(1)

from colorama import init
init(autoreset=True)

from core.downloader import TikTokDownloader
from ui.terminal_ui import TerminalUI
from config.settings import AppConfig

def main():
    """Entry point của ứng dụng"""
    try:
        print("🚀 Khởi động TikTok Downloader AI Pro...")
        
        # Khởi tạo cấu hình
        config = AppConfig()
        
        # Khởi tạo UI
        ui = TerminalUI(config)
        
        # Khởi tạo downloader
        downloader = TikTokDownloader(config)
        
        # Chạy ứng dụng
        ui.run(downloader)
        
    except KeyboardInterrupt:
        print("\n👋 Thoát ứng dụng...")
    except Exception as e:
        print(f"❌ Lỗi khởi động: {e}")

if __name__ == "__main__":
    main()