"""
Quản lý hiệu ứng hình ảnh
"""
import os
import time
import random
import math
from config.constants import Colors

class EffectsManager:
    def __init__(self):
        self.particles = []
        self.stars = []
        self.init_effects()
    
    def init_effects(self):
        """Khởi tạo hiệu ứng"""
        # Tạo particles
        for _ in range(30):
            self.particles.append({
                'x': random.randint(0, 80),
                'y': random.randint(0, 20),
                'vx': random.uniform(-0.3, 0.3),
                'vy': random.uniform(-0.3, 0.3),
                'char': random.choice('⋅∙●○◦°'),
                'color': random.choice([Colors.CYAN, Colors.MAGENTA, Colors.YELLOW, Colors.GREEN])
            })
        
        # Tạo stars
        for _ in range(20):
            self.stars.append({
                'x': random.randint(0, 80),
                'y': random.randint(0, 20),
                'speed': random.uniform(0.1, 0.3),
                'brightness': random.uniform(0.3, 1.0)
            })
    
    def clear_screen(self):
        """Xóa màn hình"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def animate_text(self, text: str, color: str = Colors.GREEN, delay: float = 0.03):
        """Hiệu ứng chữ đơn giản"""
        for char in text:
            print(f"{color}{char}{Colors.RESET}", end='', flush=True)
            time.sleep(delay)
        print()
    
    def loading_animation(self, text: str, duration: float = 2):
        """Loading animation"""
        symbols = ['⣾', '⣽', '⣻', '⢿', '⡿', '⣟', '⣯', '⣷']
        start_time = time.time()
        i = 0
        
        while time.time() - start_time < duration:
            progress = int((time.time() - start_time) / duration * 20)
            bar = "█" * progress + "░" * (20 - progress)
            symbol = symbols[i % len(symbols)]
            
            print(f"\r{Colors.CYAN}{symbol} {text} [{bar}] {Colors.RESET}", end='', flush=True)
            time.sleep(0.1)
            i += 1
        
        print(f"\r{Colors.GREEN}✅ {text} {' ' * 50}{Colors.RESET}")
    
    def matrix_effect(self, duration: float = 1):
        """Hiệu ứng Matrix đơn giản"""
        chars = "01█▓▒░"
        width = 80
        start_time = time.time()
        
        while time.time() - start_time < duration:
            line = ''.join([random.choice(chars) for _ in range(width)])
            print(f"{Colors.GREEN}{line}{Colors.RESET}")
            time.sleep(0.05)
        
        self.clear_screen()
    
    def starfield_effect(self, duration: float = 1):
        """Hiệu ứng trường sao"""
        start_time = time.time()
        
        while time.time() - start_time < duration:
            self.clear_screen()
            
            # Cập nhật stars
            for star in self.stars:
                star['x'] = (star['x'] + star['speed']) % 80
            
            # Vẽ stars
            for y in range(20):
                line = ""
                for x in range(80):
                    star_drawn = False
                    for star in self.stars:
                        if int(star['x']) == x and int(star['y']) == y:
                            brightness = int(star['brightness'] * 3)
                            char = [' ', '.', '*', '●'][min(3, brightness)]
                            line += f"{Colors.WHITE}{char}{Colors.RESET}"
                            star_drawn = True
                            break
                    if not star_drawn:
                        line += " "
                print(line)
            
            time.sleep(0.1)
        
        self.clear_screen()
    
    def particle_effect(self, duration: float = 1):
        """Hiệu ứng particle"""
        start_time = time.time()
        
        while time.time() - start_time < duration:
            self.clear_screen()
            
            # Cập nhật particles
            for p in self.particles:
                p['x'] = (p['x'] + p['vx']) % 80
                p['y'] = (p['y'] + p['vy']) % 20
            
            # Vẽ particles
            for y in range(20):
                line = ""
                for x in range(80):
                    particle_drawn = False
                    for p in self.particles:
                        if int(p['x']) == x and int(p['y']) == y:
                            line += f"{p['color']}{p['char']}{Colors.RESET}"
                            particle_drawn = True
                            break
                    if not particle_drawn:
                        line += " "
                print(line)
            
            time.sleep(0.1)
        
        self.clear_screen()
    
    def progress_bar(self, current: int, total: int, prefix: str = ""):
        """Hiển thị progress bar"""
        bar_length = 40
        percent = current / total
        filled_length = int(bar_length * percent)
        
        bar = "█" * filled_length + "░" * (bar_length - filled_length)
        percent_display = f"{percent:.1%}"
        
        print(f"\r{Colors.CYAN}{prefix} [{bar}] {percent_display} ({current}/{total}){Colors.RESET}", end='', flush=True)
        
        if current == total:
            print()