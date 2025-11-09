"""
Xử lý network và API
"""
import requests
import socket
import platform
import getpass
from typing import Dict, Optional
from config.constants import Colors

class NetworkManager:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def get_system_info(self) -> Dict:
        """Lấy thông tin hệ thống"""
        try:
            response = self.session.get('http://ip-api.com/json/', timeout=10)
            data = response.json()
            
            return {
                'ip': data.get('query', 'Unknown'),
                'city': data.get('city', 'Unknown'),
                'country': data.get('country', 'Unknown'),
                'isp': data.get('isp', 'Unknown'),
                'timezone': data.get('timezone', 'Unknown')
            }
        except:
            return {
                'ip': 'Unknown', 
                'city': 'Unknown', 
                'country': 'Unknown',
                'isp': 'Unknown',
                'timezone': 'Unknown'
            }
    
    def get_device_info(self) -> Dict:
        """Lấy thông tin device"""
        return {
            'hostname': socket.gethostname(),
            'username': getpass.getuser(),
            'platform': platform.system(),
            'processor': platform.processor() or 'Unknown',
        }
    
    def make_request(self, url: str, timeout: int = 30, retries: int = 3) -> Optional[requests.Response]:
        """Thực hiện request với retry"""
        for attempt in range(retries):
            try:
                response = self.session.get(url, timeout=timeout)
                if response.status_code == 200:
                    return response
            except requests.exceptions.RequestException as e:
                if attempt == retries - 1:
                    print(f"{Colors.RED}❌ Request failed after {retries} attempts: {e}")
                    return None
                continue
        
        return None