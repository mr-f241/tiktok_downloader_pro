"""
Cấu hình ứng dụng
"""
import json
import os
from pathlib import Path
from .constants import Colors, APIConfig, DownloadConfig

class AppConfig:
    def __init__(self):
        self.app_name = "TikTok Downloader AI Pro"
        self.version = "2.0.0"
        self.author = "Trần Văn Thành"
        self.contact = "0946855980"
        
        # Paths
        self.base_dir = Path(__file__).parent.parent
        self.download_dir = self.base_dir / "downloads"
        self.data_dir = self.base_dir / "data"
        self.config_file = self.data_dir / "config.json"
        
        # Tạo thư mục
        self.download_dir.mkdir(exist_ok=True)
        self.data_dir.mkdir(exist_ok=True)
        
        # Load config
        self.load_config()
        
        # API Config
        self.api_config = APIConfig()
        self.download_config = DownloadConfig()
        
    def load_config(self):
        """Load cấu hình từ file"""
        default_config = {
            "auto_update": True,
            "max_downloads": 100,
            "download_quality": "best",
            "enable_effects": True,
            "language": "vi"
        }
        
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    self.settings = {**default_config, **json.load(f)}
            except:
                self.settings = default_config
        else:
            self.settings = default_config
            self.save_config()
    
    def save_config(self):
        """Lưu cấu hình"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.settings, f, ensure_ascii=False, indent=2)
    
    def get(self, key, default=None):
        return self.settings.get(key, default)
    
    def set(self, key, value):
        self.settings[key] = value
        self.save_config()