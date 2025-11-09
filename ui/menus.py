"""
Quản lý menus cho ứng dụng
"""
from config.constants import Colors

class MainMenu:
    def __init__(self):
        self.menu_items = [
            f"{Colors.CYAN}1.{Colors.GREEN} 📥 Tải video TikTok",
            f"{Colors.CYAN}2.{Colors.GREEN} ⚙️  Cài đặt", 
            f"{Colors.CYAN}3.{Colors.GREEN} 📊 Lịch sử download",
            f"{Colors.CYAN}4.{Colors.GREEN} 🆘 Trợ giúp",
            f"{Colors.CYAN}5.{Colors.RED} 🚪 Thoát"
        ]
    
    def show_main_menu(self, current_time: str):
        """Hiển thị menu chính"""
        print(f"\n{Colors.PURPLE}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Colors.CYAN}║{Colors.BOLD}              🎪 MENU CHÍNH - {current_time}              {Colors.RESET}{Colors.CYAN}║")
        print(f"{Colors.PURPLE}╠══════════════════════════════════════════════════════════════╣")
        
        for item in self.menu_items:
            print(f"{Colors.CYAN}║   {item}{' ' * (40 - len(item))}{Colors.CYAN}║")
        
        print(f"{Colors.PURPLE}╚══════════════════════════════════════════════════════════════╝")
        
        while True:
            choice = input(f"\n{Colors.YELLOW}🎪 Chọn chức năng {Colors.CYAN}(1-5){Colors.YELLOW}: {Colors.GREEN}").strip()
            
            if choice in ['1', '2', '3', '4', '5']:
                return choice
            else:
                print(f"{Colors.RED}❌ Lựa chọn không hợp lệ! Vui lòng chọn 1-5")

class SettingsMenu:
    def __init__(self, config):
        self.config = config
    
    def show_settings(self):
        """Hiển thị menu cài đặt"""
        while True:
            print(f"\n{Colors.PURPLE}╔══════════════════════════════════════════════════════════════╗")
            print(f"{Colors.CYAN}║{Colors.BOLD}                    ⚙️ CÀI ĐẶT ỨNG DỤNG                 {Colors.RESET}{Colors.CYAN}║")
            print(f"{Colors.PURPLE}╠══════════════════════════════════════════════════════════════╣")
            
            settings = [
                f"{Colors.CYAN}1.{Colors.GREEN} Tự động cập nhật: {Colors.YELLOW}{'BẬT' if self.config.get('auto_update') else 'TẮT'}",
                f"{Colors.CYAN}2.{Colors.GREEN} Số video tối đa: {Colors.YELLOW}{self.config.get('max_downloads')}",
                f"{Colors.CYAN}3.{Colors.GREEN} Chất lượng video: {Colors.YELLOW}{self.config.get('download_quality')}",
                f"{Colors.CYAN}4.{Colors.GREEN} Hiệu ứng hình ảnh: {Colors.YELLOW}{'BẬT' if self.config.get('enable_effects') else 'TẮT'}",
                f"{Colors.CYAN}5.{Colors.GREEN} Ngôn ngữ: {Colors.YELLOW}{self.config.get('language')}",
                f"{Colors.CYAN}6.{Colors.GREEN} 🔙 Quay lại menu chính"
            ]
            
            for setting in settings:
                print(f"{Colors.CYAN}║   {setting}{' ' * (30 - len(setting))}{Colors.CYAN}║")
            
            print(f"{Colors.PURPLE}╚══════════════════════════════════════════════════════════════╝")
            
            choice = input(f"\n{Colors.YELLOW}🎪 Chọn cài đặt {Colors.CYAN}(1-6){Colors.YELLOW}: {Colors.GREEN}").strip()
            
            if choice == '6':
                break
            elif choice in ['1', '2', '3', '4', '5']:
                self.handle_setting_change(choice)
            else:
                print(f"{Colors.RED}❌ Lựa chọn không hợp lệ!")
    
    def handle_setting_change(self, choice):
        """Xử lý thay đổi cài đặt"""
        if choice == '1':
            new_value = not self.config.get('auto_update')
            self.config.set('auto_update', new_value)
            status = "BẬT" if new_value else "TẮT"
            print(f"{Colors.GREEN}✅ Đã {status} tự động cập nhật")
            
        elif choice == '2':
            try:
                new_value = int(input(f"{Colors.YELLOW}🎪 Nhập số video tối đa: {Colors.GREEN}"))
                if 1 <= new_value <= 1000:
                    self.config.set('max_downloads', new_value)
                    print(f"{Colors.GREEN}✅ Đã đặt số video tối đa: {new_value}")
                else:
                    print(f"{Colors.RED}❌ Vui lòng nhập số từ 1-1000")
            except ValueError:
                print(f"{Colors.RED}❌ Vui lòng nhập số hợp lệ!")
                
        elif choice == '3':
            qualities = ['best', '1080p', '720p', '480p']
            print(f"\n{Colors.CYAN}Chọn chất lượng:")
            for i, quality in enumerate(qualities, 1):
                print(f"  {Colors.YELLOW}{i}.{Colors.GREEN} {quality}")
            
            try:
                quality_choice = int(input(f"{Colors.YELLOW}🎪 Chọn chất lượng (1-4): {Colors.GREEN}"))
                if 1 <= quality_choice <= 4:
                    self.config.set('download_quality', qualities[quality_choice-1])
                    print(f"{Colors.GREEN}✅ Đã đặt chất lượng: {qualities[quality_choice-1]}")
                else:
                    print(f"{Colors.RED}❌ Lựa chọn không hợp lệ!")
            except ValueError:
                print(f"{Colors.RED}❌ Vui lòng nhập số hợp lệ!")
                
        elif choice == '4':
            new_value = not self.config.get('enable_effects')
            self.config.set('enable_effects', new_value)
            status = "BẬT" if new_value else "TẮT"
            print(f"{Colors.GREEN}✅ Đã {status} hiệu ứng hình ảnh")
            
        elif choice == '5':
            languages = ['vi', 'en']
            print(f"\n{Colors.CYAN}Chọn ngôn ngữ:")
            print(f"  {Colors.YELLOW}1.{Colors.GREEN} Tiếng Việt")
            print(f"  {Colors.YELLOW}2.{Colors.GREEN} English")
            
            try:
                lang_choice = int(input(f"{Colors.YELLOW}🎪 Chọn ngôn ngữ (1-2): {Colors.GREEN}"))
                if 1 <= lang_choice <= 2:
                    self.config.set('language', languages[lang_choice-1])
                    lang_name = "Tiếng Việt" if lang_choice == 1 else "English"
                    print(f"{Colors.GREEN}✅ Đã đặt ngôn ngữ: {lang_name}")
                else:
                    print(f"{Colors.RED}❌ Lựa chọn không hợp lệ!")
            except ValueError:
                print(f"{Colors.RED}❌ Vui lòng nhập số hợp lệ!")