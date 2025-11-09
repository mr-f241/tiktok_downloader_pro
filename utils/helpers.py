"""
Các hàm tiện ích
"""
import sys
import subprocess
import requests
from typing import Optional
from config.constants import Colors

def install_package(package: str) -> bool:
    """Cài đặt package"""
    try:
        __import__(package)
        return True
    except ImportError:
        print(f"{Colors.CYAN}📦 Đang cài đặt {package}...{Colors.RESET}")
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", package
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except:
            return False

def check_internet_connection() -> bool:
    """Kiểm tra kết nối internet"""
    try:
        response = requests.get("https://www.google.com", timeout=5)
        return response.status_code == 200
    except:
        return False

def format_file_size(size_bytes: int) -> str:
    """Định dạng kích thước file"""
    if size_bytes == 0:
        return "0B"
    
    size_names = ["B", "KB", "MB", "GB"]
    i = 0
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1
    
    return f"{size_bytes:.1f}{size_names[i]}"

def format_number(number: int) -> str:
    """Định dạng số"""
    if number >= 1_000_000:
        return f"{number/1_000_000:.1f}M"
    elif number >= 1_000:
        return f"{number/1_000:.1f}K"
    else:
        return str(number)

def extract_video_id(url: str) -> Optional[str]:
    """Trích xuất video ID từ URL"""
    import re
    patterns = [
        r'/video/(\d+)',
        r'tiktok\.com.*?(\d{19})', 
        r'@[\w\.-]+/video/(\d+)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    
    return None

def validate_url(url: str) -> bool:
    """Validate URL TikTok"""
    patterns = [
        r'https?://(www\.)?tiktok\.com/',
        r'https?://vm\.tiktok\.com/',
        r'https?://vt\.tiktok\.com/'
    ]
    
    import re
    for pattern in patterns:
        if re.search(pattern, url):
            return True
    
    return False