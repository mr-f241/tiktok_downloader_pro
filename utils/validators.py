"""
Validation dữ liệu
"""
import re
from typing import Tuple, Dict
from config.constants import Colors

class Validators:
    @staticmethod
    def validate_username(username: str) -> Tuple[bool, str]:
        """Validate username TikTok"""
        if not username:
            return False, "Username không được để trống"
        
        # Tự động thêm @ nếu thiếu
        if not username.startswith('@'):
            username = '@' + username
        
        # Kiểm tra độ dài
        if len(username) < 2:
            return False, "Username quá ngắn"
        
        if len(username) > 30:
            return False, "Username quá dài"
        
        # Kiểm tra ký tự hợp lệ
        if not re.match(r'^@[a-zA-Z0-9._]+$', username):
            return False, "Username chứa ký tự không hợp lệ"
        
        return True, username
    
    @staticmethod
    def validate_download_count(count_str: str, max_count: int) -> Tuple[bool, int]:
        """Validate số lượng download"""
        if not count_str:
            return False, 0
        
        if count_str.lower() == 'all':
            return True, max_count
        
        try:
            count = int(count_str)
            if count < 1:
                return False, 0
            if count > max_count:
                return False, 0
            return True, count
        except ValueError:
            return False, 0
    
    @staticmethod
    def validate_path(path: str) -> Tuple[bool, str]:
        """Validate đường dẫn"""
        import os
        from pathlib import Path
        
        try:
            path_obj = Path(path)
            
            # Kiểm tra nếu là thư mục tồn tại
            if path_obj.exists() and not path_obj.is_dir():
                return False, "Đường dẫn phải là thư mục"
            
            # Kiểm tra quyền ghi
            if path_obj.exists():
                test_file = path_obj / ".write_test"
                try:
                    test_file.touch()
                    test_file.unlink()
                except:
                    return False, "Không có quyền ghi vào thư mục"
            
            return True, str(path_obj.absolute())
            
        except Exception as e:
            return False, f"Lỗi đường dẫn: {e}"