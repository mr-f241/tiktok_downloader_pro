"""
Giao diện terminal thông minh - BẢN ĐẦY ĐỦ
"""
import time
import threading
from datetime import datetime
from .effects import EffectsManager
from .menus import MainMenu, SettingsMenu
from utils.validators import Validators
from utils.helpers import check_internet_connection, format_number
from config.constants import Colors

class TerminalUI:
    def __init__(self, config):
        self.config = config
        self.effects = EffectsManager()
        self.main_menu = MainMenu()
        self.settings_menu = SettingsMenu(config)
        self.running = True
        self.current_time = ""
        
    def start_time_thread(self):
        """Thread cập nhật thời gian"""
        def update_time():
            while self.running:
                self.current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                time.sleep(1)
        
        thread = threading.Thread(target=update_time, daemon=True)
        thread.start()
    
    def show_intro(self):
        """Hiển thị intro thông minh"""
        self.effects.clear_screen()
        
        if self.config.get('enable_effects'):
            self.effects.matrix_effect(0.5)
            self.effects.starfield_effect(0.5)
        
        # Kiểm tra internet
        if not check_internet_connection():
            print(f"{Colors.RED}⚠️ CẢNH BÁO: Không có kết nối internet!{Colors.RESET}")
            time.sleep(2)
        
        intro_text = f"""
{Colors.PURPLE}╔══════════════════════════════════════════════════════════════╗
{Colors.CYAN}║{Colors.BOLD}              🎭 TIKTOK DOWNLOADER AI PRO              {Colors.RESET}{Colors.CYAN}║
{Colors.PURPLE}╠══════════════════════════════════════════════════════════════╣
{Colors.GREEN}║ {Colors.YELLOW}🚀 Phiên bản: {self.config.version} - AI Enhanced           {Colors.GREEN}║
{Colors.GREEN}║ {Colors.BLUE}🎯 Tác giả: {self.config.author} - {self.config.contact}    {Colors.GREEN}║
{Colors.GREEN}║ {Colors.MAGENTA}📁 Thư mục: {self.config.download_dir}         {Colors.GREEN}║
{Colors.GREEN}║ {Colors.CYAN}🤖 Tính năng: Auto Scan • Smart Download • AI Filter {Colors.GREEN}║
{Colors.PURPLE}╚══════════════════════════════════════════════════════════════╝
        """
        print(intro_text)
        time.sleep(1)
    
    def smart_username_input(self):
        """Input username thông minh"""
        while True:
            username = input(f"\n{Colors.CYAN}🎪 Nhập username TikTok {Colors.YELLOW}(@username){Colors.CYAN}: {Colors.GREEN}").strip()
            
            if not username:
                self.effects.animate_text("❌ Vui lòng nhập username!", Colors.RED)
                continue
            
            # Validate username
            is_valid, result = Validators.validate_username(username)
            if is_valid:
                return result
            else:
                self.effects.animate_text(f"⚠️ {result}", Colors.YELLOW)
    
    def show_download_options(self, video_count):
        """Hiển thị options download thông minh"""
        print(f"\n{Colors.GREEN}🎯 Tìm thấy {Colors.RED}{video_count}{Colors.GREEN} videos")
        
        options = [
            f"{Colors.CYAN}1.{Colors.YELLOW} Tải tất cả videos",
            f"{Colors.CYAN}2.{Colors.YELLOW} Tải số lượng cụ thể", 
            f"{Colors.CYAN}3.{Colors.YELLOW} Tải videos mới nhất (20 video)",
            f"{Colors.CYAN}4.{Colors.YELLOW} Lọc theo lượt thích (>= 10k)",
            f"{Colors.CYAN}5.{Colors.YELLOW} Tải theo khoảng thời gian",
            f"{Colors.CYAN}6.{Colors.YELLOW} 🔙 Quay lại menu chính"
        ]
        
        for option in options:
            print(f"   {option}")
        
        while True:
            choice = input(f"\n{Colors.CYAN}🎪 Chọn option {Colors.YELLOW}(1-6){Colors.CYAN}: {Colors.GREEN}").strip()
            
            if choice in ['1', '2', '3', '4', '5', '6']:
                return choice
            else:
                self.effects.animate_text("❌ Lựa chọn không hợp lệ!", Colors.RED)
    
    def run(self, downloader):
        """Chạy ứng dụng chính"""
        self.start_time_thread()
        self.show_intro()
        
        while self.running:
            try:
                # Hiển thị menu chính
                choice = self.main_menu.show_main_menu(self.current_time)
                
                if choice == '1':
                    self.handle_download(downloader)
                elif choice == '2':
                    self.settings_menu.show_settings()
                elif choice == '3':
                    self.show_history(downloader)
                elif choice == '4':
                    self.show_help()
                elif choice == '5':
                    self.exit_app()
                    break
                    
            except KeyboardInterrupt:
                self.exit_app()
                break
            except Exception as e:
                self.effects.animate_text(f"❌ Lỗi: {e}", Colors.RED)
                time.sleep(2)
    
    def handle_download(self, downloader):
        """Xử lý download"""
        username = self.smart_username_input()
        
        # Quét thông tin user
        self.effects.loading_animation(f"Đang quét thông tin {username}", 2)
        user_info = downloader.scanner.get_user_info(username)
        
        if not user_info:
            self.effects.animate_text("❌ Không tìm thấy user hoặc user đã bị xóa!", Colors.RED)
            return
        
        # Hiển thị thông tin user
        downloader.scanner.display_user_info(user_info, self.current_time)
        
        # Quét videos
        self.effects.loading_animation(f"Đang quét videos của {username}", 3)
        videos = downloader.scanner.scan_videos(username)
        
        if not videos:
            self.effects.animate_text("❌ User không có video nào hoặc video đã bị xóa!", Colors.RED)
            return
        
        # Chọn option download
        option = self.show_download_options(len(videos))
        
        if option == '6':
            return
        
        # Thực hiện download
        downloader.start_download(username, videos, option, self.current_time)
    
    def show_history(self, downloader):
        """Hiển thị lịch sử"""
        self.effects.clear_screen()
        
        history = downloader.file_manager.get_download_history()
        stats = downloader.file_manager.get_download_stats()
        
        print(f"\n{Colors.PURPLE}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Colors.CYAN}║{Colors.BOLD}                  📊 LỊCH SỬ DOWNLOAD                 {Colors.RESET}{Colors.CYAN}║")
        print(f"{Colors.PURPLE}╠══════════════════════════════════════════════════════════════╣")
        
        print(f"{Colors.CYAN}║ {Colors.GREEN}📈 Tổng số lần download: {Colors.YELLOW}{stats['total_downloads']}")
        print(f"{Colors.CYAN}║ {Colors.BLUE}🎬 Tổng số video: {Colors.MAGENTA}{stats['total_videos']}")
        print(f"{Colors.CYAN}║ {Colors.GREEN}✅ Thành công: {Colors.CYAN}{stats['total_success']} {Colors.RED}| ❌ Thất bại: {Colors.CYAN}{stats['total_failed']}")
        print(f"{Colors.CYAN}║ {Colors.YELLOW}📊 Tỷ lệ thành công: {Colors.GREEN}{stats['success_rate']}%")
        
        if history:
            print(f"{Colors.PURPLE}╠══════════════════════════════════════════════════════════════╣")
            print(f"{Colors.CYAN}║ {Colors.BOLD}LỊCH SỬ GẦN ĐÂY:{Colors.RESET}")
            
            for i, record in enumerate(history[-5:]):  # Hiển thị 5 bản ghi gần nhất
                username = record.get('username', 'Unknown')
                success = record.get('success_count', 0)
                total = record.get('video_count', 0)
                date = record.get('date', 'Unknown')
                
                print(f"{Colors.CYAN}║ {Colors.YELLOW}{i+1}.{Colors.GREEN} @{username} {Colors.CYAN}-{Colors.MAGENTA} {success}/{total} {Colors.CYAN}-{Colors.BLUE} {date}")
        
        print(f"{Colors.PURPLE}╚══════════════════════════════════════════════════════════════╝")
        
        input(f"\n{Colors.CYAN}🎪 Nhấn Enter để tiếp tục...")
    
    def show_help(self):
        """Hiển thị trợ giúp"""
        self.effects.clear_screen()
        help_text = f"""
{Colors.PURPLE}🆘 TRỢ GIÚP SỬ DỤNG

{Colors.CYAN}🎯 CÁCH SỬ DỤNG:
{Colors.YELLOW}1.{Colors.GREEN} Nhập username TikTok (có hoặc không có @)
{Colors.YELLOW}2.{Colors.GREEN} Chọn phương thức download phù hợp
{Colors.YELLOW}3.{Colors.GREEN} Chờ hệ thống quét và tải video

{Colors.CYAN}🤖 TÍNH NĂNG THÔNG MINH:
{Colors.GREEN}• {Colors.YELLOW}Auto Detect{Colors.GREEN}: Tự động nhận diện username
{Colors.GREEN}• {Colors.YELLOW}Smart Filter{Colors.GREEN}: Lọc video theo tiêu chí
{Colors.GREEN}• {Colors.YELLOW}Batch Download{Colors.GREEN}: Tải hàng loạt thông minh
{Colors.GREEN}• {Colors.YELLOW}Real-time Tracking{Colors.GREEN}: Theo dõi thời gian thực
{Colors.GREEN}• {Colors.YELLOW}History Tracking{Colors.GREEN}: Lưu lịch sử download

{Colors.CYAN}📞 HỖ TRỢ:
{Colors.GREEN}Tác giả: {Colors.YELLOW}{self.config.author}
{Colors.GREEN}Contact: {Colors.YELLOW}{self.config.contact}

{Colors.CYAN}⚠️ LƯU Ý:
{Colors.YELLOW}•{Colors.GREEN} Ứng dụng cần kết nối internet để hoạt động
{Colors.YELLOW}•{Colors.GREEN} Một số video có thể không tải được do giới hạn của TikTok
{Colors.YELLOW}•{Colors.GREEN} Sử dụng đúng mục đích và tuân thủ luật bản quyền
        """
        print(help_text)
        input(f"\n{Colors.CYAN}🎪 Nhấn Enter để tiếp tục...")
    
    def exit_app(self):
        """Thoát ứng dụng"""
        self.running = False
        self.effects.clear_screen()
        
        if self.config.get('enable_effects'):
            self.effects.particle_effect(0.5)
        
        farewell = f"""
{Colors.PURPLE}╔══════════════════════════════════════════════════════════════╗
{Colors.CYAN}║{Colors.BOLD}              🎭 CẢM ƠN ĐÃ SỬ DỤNG!                    {Colors.RESET}{Colors.CYAN}║  
{Colors.PURPLE}╠══════════════════════════════════════════════════════════════╣
{Colors.GREEN}║ {Colors.YELLOW}📁 Files đã lưu tại: {self.config.download_dir}   {Colors.GREEN}║
{Colors.GREEN}║ {Colors.BLUE}🕐 Thời gian thoát: {self.current_time}            {Colors.GREEN}║
{Colors.GREEN}║ {Colors.MAGENTA}🎯 Hẹn gặp lại trong phiên bản kế tiếp!          {Colors.GREEN}║
{Colors.PURPLE}╚══════════════════════════════════════════════════════════════╝
        """
        print(farewell)
        time.sleep(2)
        self.effects.clear_screen()