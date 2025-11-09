"""
Downloader thông minh - BẢN HOÀN CHỈNH
"""
import os
import time
from pathlib import Path
from typing import List
from .scanner import SmartScanner
from .file_manager import FileManager
from config.constants import Colors

class TikTokDownloader:
    def __init__(self, config):
        self.config = config
        self.scanner = SmartScanner(config)
        self.file_manager = FileManager(config)
        
    def start_download(self, username: str, videos: List[str], option: str, current_time: str):
        """Bắt đầu download thông minh"""
        clean_username = username.replace('@', '').strip()
        
        # Xác định videos cần tải
        videos_to_download = self._filter_videos(videos, option)
        
        if not videos_to_download:
            print(f"{Colors.RED}❌ Không có video nào phù hợp với lựa chọn!")
            return
        
        # Tạo thư mục
        user_dir = self.file_manager.create_user_directory(clean_username)
        
        # Xác nhận download
        if not self._confirm_download(len(videos_to_download), user_dir, current_time):
            return
        
        # Lưu thông tin user
        user_info = self.scanner.get_user_info(username)
        if user_info:
            self.file_manager.save_user_info(clean_username, user_info)
        
        # Thực hiện download
        success_count = 0
        failed_count = 0
        
        print(f"\n{Colors.CYAN}🚀 Bắt đầu download {len(videos_to_download)} videos...")
        
        for i, video_url in enumerate(videos_to_download, 1):
            print(f"\n{Colors.BLUE}📥 Đang tải video {i}/{len(videos_to_download)}")
            print(f"{Colors.YELLOW}🔗 URL: {video_url}")
            
            filename = user_dir / f"video_{i:04d}.mp4"
            
            if self._download_single_video(video_url, filename):
                success_count += 1
                print(f"{Colors.GREEN}✅ Thành công: Video {i}")
                
                # Hiển thị kích thước file
                if filename.exists():
                    size = filename.stat().st_size
                    from utils.helpers import format_file_size
                    print(f"{Colors.CYAN}💾 Kích thước: {format_file_size(size)}")
            else:
                failed_count += 1
                print(f"{Colors.RED}❌ Thất bại: Video {i}")
            
            # Delay giữa các lần download
            if i < len(videos_to_download):
                self._countdown_delay(2, current_time)
        
        # Lưu lịch sử download
        self.file_manager.save_download_history(
            clean_username, 
            len(videos_to_download), 
            success_count, 
            user_dir
        )
        
        # Hiển thị kết quả
        self._show_results(success_count, failed_count, user_dir, current_time)
    
    def _filter_videos(self, videos: List[str], option: str) -> List[str]:
        """Lọc videos theo option"""
        if option == '1':  # Tất cả
            return videos
        elif option == '2':  # Số lượng cụ thể
            count = self._get_download_count(len(videos))
            return videos[:count]
        elif option == '3':  # Mới nhất
            return videos[:20]
        elif option == '4':  # Filter by likes (placeholder)
            return videos[:10]  # Tạm thời trả về 10 video đầu
        elif option == '5':  # Theo thời gian (placeholder)
            return videos[:15]  # Tạm thời trả về 15 video đầu
        else:
            return videos[:20]  # Mặc định
    
    def _get_download_count(self, max_count: int) -> int:
        """Lấy số lượng download từ user"""
        while True:
            try:
                count_input = input(f"\n{Colors.CYAN}🎪 Nhập số lượng video (1-{max_count} hoặc 'all'): {Colors.GREEN}").strip()
                
                if count_input.lower() == 'all':
                    return max_count
                
                count = int(count_input)
                if 1 <= count <= max_count:
                    return count
                else:
                    print(f"{Colors.RED}❌ Vui lòng nhập số từ 1 đến {max_count}")
            except ValueError:
                print(f"{Colors.RED}❌ Vui lòng nhập số hợp lệ!")
    
    def _confirm_download(self, count: int, directory: Path, current_time: str):
        """Xác nhận download"""
        print(f"\n{Colors.RED}🎯 CHUẨN BỊ TẢI {Colors.GREEN}{count} {Colors.RED}VIDEOS")
        print(f"{Colors.YELLOW}📁 Thư mục: {Colors.CYAN}{directory}")
        print(f"{Colors.MAGENTA}🕐 Thời gian bắt đầu: {Colors.GREEN}{current_time}")
        
        # Kiểm tra dung lượng ước tính (giả sử mỗi video ~50MB)
        estimated_size = count * 50
        print(f"{Colors.ORANGE}💾 Dung lượng ước tính: ~{estimated_size}MB")
        
        confirm = input(f"\n{Colors.MAGENTA}🎪 Nhập 'YES' để xác nhận: {Colors.GREEN}")
        if confirm.upper() != 'YES':
            print(f"{Colors.RED}🚫 Đã hủy download!")
            return False
        return True
    
    def _download_single_video(self, video_url: str, filename: Path) -> bool:
        """Tải single video"""
        try:
            import yt_dlp
            
            ydl_opts = {
                'outtmpl': str(filename),
                'format': self.config.get('download_quality', 'best'),
                'quiet': True,
                'retries': 3,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([video_url])
            
            return filename.exists() and filename.stat().st_size > 1024
            
        except Exception as e:
            print(f"{Colors.RED}❌ Lỗi download: {e}")
            return False
    
    def _countdown_delay(self, seconds: int, current_time: str):
        """Hiển thị countdown"""
        for sec in range(seconds, 0, -1):
            print(f"\r{Colors.YELLOW}⏳ Chờ {sec}s... | Thời gian: {current_time}", end='', flush=True)
            time.sleep(1)
        print("\r" + " " * 50, end='\r')
    
    def _show_results(self, success: int, failed: int, directory: Path, current_time: str):
        """Hiển thị kết quả"""
        print(f"\n{Colors.PURPLE}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Colors.CYAN}║{Colors.BOLD}              🎊 HOÀN THÀNH DOWNLOAD!                 {Colors.RESET}{Colors.CYAN}║")
        print(f"{Colors.PURPLE}╠══════════════════════════════════════════════════════════════╣")
        print(f"{Colors.CYAN}║ {Colors.GREEN}✅ Thành công: {Colors.WHITE}{success} videos")
        print(f"{Colors.CYAN}║ {Colors.RED}❌ Thất bại: {Colors.WHITE}{failed} videos")
        
        if success > 0:
            success_rate = (success / (success + failed)) * 100
            print(f"{Colors.CYAN}║ {Colors.YELLOW}📊 Tỷ lệ thành công: {Colors.GREEN}{success_rate:.1f}%")
        
        print(f"{Colors.CYAN}║ {Colors.BLUE}📁 Thư mục: {Colors.YELLOW}{directory}")
        print(f"{Colors.CYAN}║ {Colors.MAGENTA}🕐 Hoàn thành lúc: {Colors.GREEN}{current_time}")
        print(f"{Colors.PURPLE}╚══════════════════════════════════════════════════════════════╝")
        
        if success > 0:
            print(f"\n{Colors.GREEN}🎉 Download hoàn tất! Kiểm tra files trong thư mục trên.")
        else:
            print(f"\n{Colors.RED}😞 Không có video nào được tải thành công.")
        
        input(f"\n{Colors.CYAN}🎪 Nhấn Enter để tiếp tục...")