"""
Quản lý file và thư mục
"""
import json
import shutil
from pathlib import Path
from datetime import datetime
from typing import Dict, List
from config.constants import Colors

class FileManager:
    def __init__(self, config):
        self.config = config
        self.history_file = self.config.data_dir / "history.json"
        self.users_file = self.config.data_dir / "users.json"
        self._init_files()
    
    def _init_files(self):
        """Khởi tạo file dữ liệu"""
        # Tạo file history nếu chưa có
        if not self.history_file.exists():
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump({"downloads": [], "users": {}}, f, ensure_ascii=False, indent=2)
        
        # Tạo file users nếu chưa có
        if not self.users_file.exists():
            with open(self.users_file, 'w', encoding='utf-8') as f:
                json.dump({}, f, ensure_ascii=False, indent=2)
    
    def create_user_directory(self, username: str) -> Path:
        """Tạo thư mục cho user"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        dir_name = f"{username}_{timestamp}"
        user_dir = self.config.download_dir / dir_name
        user_dir.mkdir(parents=True, exist_ok=True)
        return user_dir
    
    def save_download_history(self, username: str, video_count: int, success_count: int, download_dir: Path):
        """Lưu lịch sử download"""
        try:
            with open(self.history_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            download_record = {
                "username": username,
                "video_count": video_count,
                "success_count": success_count,
                "failed_count": video_count - success_count,
                "download_dir": str(download_dir),
                "timestamp": datetime.now().isoformat(),
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            data["downloads"].append(download_record)
            
            # Giới hạn lịch sử 100 bản ghi
            if len(data["downloads"]) > 100:
                data["downloads"] = data["downloads"][-100:]
            
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                
        except Exception as e:
            print(f"{Colors.RED}❌ Lỗi lưu lịch sử: {e}")
    
    def get_download_history(self) -> List[Dict]:
        """Lấy lịch sử download"""
        try:
            with open(self.history_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data.get("downloads", [])
        except:
            return []
    
    def save_user_info(self, username: str, user_info: Dict):
        """Lưu thông tin user"""
        try:
            with open(self.users_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            data[username] = {
                **user_info,
                "last_updated": datetime.now().isoformat(),
                "update_count": data.get(username, {}).get("update_count", 0) + 1
            }
            
            with open(self.users_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                
        except Exception as e:
            print(f"{Colors.RED}❌ Lỗi lưu thông tin user: {e}")
    
    def get_user_info(self, username: str) -> Dict:
        """Lấy thông tin user từ cache"""
        try:
            with open(self.users_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data.get(username, {})
        except:
            return {}
    
    def get_disk_usage(self) -> Dict:
        """Lấy thông tin sử dụng disk"""
        total, used, free = shutil.disk_usage(self.config.download_dir)
        
        return {
            "total_gb": total // (2**30),
            "used_gb": used // (2**30),
            "free_gb": free // (2**30),
            "used_percent": (used / total) * 100
        }
    
    def cleanup_old_downloads(self, keep_days: int = 30):
        """Dọn dẹp download cũ"""
        try:
            current_time = datetime.now().timestamp()
            cutoff_time = keep_days * 24 * 60 * 60  # seconds
            
            for item in self.config.download_dir.iterdir():
                if item.is_dir():
                    # Kiểm tra thời gian tạo
                    stat = item.stat()
                    if current_time - stat.st_ctime > cutoff_time:
                        shutil.rmtree(item)
                        print(f"{Colors.YELLOW}🗑️ Đã xóa thư mục cũ: {item.name}")
                        
        except Exception as e:
            print(f"{Colors.RED}❌ Lỗi dọn dẹp: {e}")
    
    def get_download_stats(self) -> Dict:
        """Lấy thống kê download"""
        history = self.get_download_history()
        
        if not history:
            return {"total_downloads": 0, "success_rate": 0, "total_videos": 0}
        
        total_downloads = len(history)
        total_videos = sum(record.get("video_count", 0) for record in history)
        total_success = sum(record.get("success_count", 0) for record in history)
        
        success_rate = (total_success / total_videos * 100) if total_videos > 0 else 0
        
        return {
            "total_downloads": total_downloads,
            "total_videos": total_videos,
            "success_rate": round(success_rate, 1),
            "total_success": total_success,
            "total_failed": total_videos - total_success
        }