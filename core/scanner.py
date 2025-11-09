"""
Scanner thông minh cho TikTok - BẢN HOÀN CHỈNH
"""
import requests
import time
from typing import List, Dict
from config.constants import Colors

class SmartScanner:
    def __init__(self, config):
        self.config = config
        
    def get_user_info(self, username: str) -> Dict:
        """Lấy thông tin user thông minh"""
        clean_username = username.replace('@', '').strip()
        
        # Thử nhiều API endpoints
        apis = [
            f"https://www.tikwm.com/api/user/info?unique_id=@{clean_username}",
            f"https://api.tiktokuserinfo.com/user/info?username={clean_username}",
        ]
        
        for api_url in apis:
            try:
                response = requests.get(api_url, timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    user_data = self._extract_user_data(data)
                    if user_data:
                        return user_data
            except:
                continue
                
        return None
    
    def _extract_user_data(self, data: Dict) -> Dict:
        """Trích xuất dữ liệu user từ response"""
        user_data = (data.get('data', {}).get('user') or 
                    data.get('user') or 
                    data.get('data') or {})
        
        if not user_data:
            return None
            
        return {
            'nickname': user_data.get('nickname', 'N/A'),
            'unique_id': user_data.get('unique_id', 'N/A'),
            'signature': user_data.get('signature', 'No bio'),
            'follower_count': user_data.get('follower_count', user_data.get('fans', 0)),
            'following_count': user_data.get('following_count', user_data.get('follow', 0)),
            'heart_count': user_data.get('heart_count', user_data.get('heart', 0)),
            'video_count': user_data.get('video_count', user_data.get('video', 0)),
            'verified': user_data.get('verified', False),
            'private': user_data.get('private', False),
            'avatar': user_data.get('avatar', '')
        }
    
    def scan_videos(self, username: str) -> List[str]:
        """Quét videos với multiple methods"""
        clean_username = username.replace('@', '').strip()
        all_videos = []
        
        print(f"\n{Colors.CYAN}🔍 Đang quét videos của @{clean_username}...")
        
        # Method 1: TikTok API
        api_videos = self._scan_via_api(clean_username)
        all_videos.extend(api_videos)
        
        # Method 2: Web scraping (có thể thêm sau)
        # web_videos = self._scan_via_web(clean_username)
        # all_videos.extend(web_videos)
        
        # Remove duplicates
        unique_videos = list(set(all_videos))
        print(f"{Colors.GREEN}✅ Tìm thấy {len(unique_videos)} videos duy nhất")
        
        return unique_videos
    
    def _scan_via_api(self, username: str) -> List[str]:
        """Quét videos qua API"""
        videos = []
        
        for page in range(1, 6):  # Quét 5 trang
            try:
                cursor = (page - 1) * 30
                api_url = f"https://www.tikwm.com/api/user/posts?unique_id=@{username}&count=30&cursor={cursor}"
                
                response = requests.get(api_url, timeout=30)
                if response.status_code == 200:
                    data = response.json()
                    if data.get('data', {}).get('videos'):
                        for video in data['data']['videos']:
                            video_id = video.get('video_id', '')
                            if video_id:
                                video_url = f"https://www.tiktok.com/@{username}/video/{video_id}"
                                videos.append(video_url)
                        print(f"{Colors.BLUE}📄 Trang {page}: +{len(data['data']['videos'])} videos")
                    else:
                        # Không còn video nào
                        break
                else:
                    print(f"{Colors.YELLOW}⚠️ Trang {page}: Lỗi API")
                
                time.sleep(0.5)  # Delay để tránh bị block
                
            except Exception as e:
                print(f"{Colors.RED}❌ Lỗi quét trang {page}: {e}")
                continue
        
        return videos
    
    def display_user_info(self, user_info: Dict, current_time: str):
        """Hiển thị thông tin user"""
        print(f"\n{Colors.PURPLE}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Colors.CYAN}║{Colors.BOLD}              🎪 THÔNG TIN USER - {current_time}             {Colors.RESET}{Colors.CYAN}║")
        print(f"{Colors.PURPLE}╠══════════════════════════════════════════════════════════════╣")
        
        verified = f"{Colors.GREEN}CÓ {Colors.GOLD}⭐" if user_info.get('verified') else f"{Colors.RED}KHÔNG"
        private = f"{Colors.RED}RIÊNG TƯ 🔒" if user_info.get('private') else f"{Colors.GREEN}CÔNG KHAI 🔓"
        
        print(f"{Colors.CYAN}║ {Colors.GREEN}📛 Tên: {Colors.YELLOW}{user_info.get('nickname', 'N/A')}")
        print(f"{Colors.CYAN}║ {Colors.BLUE}🆔 Username: {Colors.MAGENTA}@{user_info.get('unique_id', 'N/A')}")
        print(f"{Colors.CYAN}║ {Colors.GOLD}✅ Xác thực: {verified}")
        print(f"{Colors.CYAN}║ {Colors.PINK}🔒 Trạng thái: {private}")
        print(f"{Colors.CYAN}║ {Colors.ORANGE}👥 Followers: {Colors.GREEN}{user_info.get('follower_count', 0):,}")
        print(f"{Colors.CYAN}║ {Colors.PURPLE}📹 Số video: {Colors.BLUE}{user_info.get('video_count', 0):,}")
        print(f"{Colors.CYAN}║ {Colors.CYAN}❤️  Tổng lượt thích: {Colors.MAGENTA}{user_info.get('heart_count', 0):,}")
        
        signature = user_info.get('signature', 'No bio')
        if len(signature) > 60:
            signature = signature[:60] + "..."
        print(f"{Colors.CYAN}║ {Colors.GOLD}📝 Bio: {Colors.SILVER}{signature}")
        
        print(f"{Colors.PURPLE}╚══════════════════════════════════════════════════════════════╝")