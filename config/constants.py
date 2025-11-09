"""
Constants và màu sắc
"""
class Colors:
    RED = '\033[38;5;196m'
    GREEN = '\033[38;5;46m'
    YELLOW = '\033[38;5;226m'
    BLUE = '\033[38;5;51m'
    MAGENTA = '\033[38;5;201m'
    CYAN = '\033[38;5;87m'
    ORANGE = '\033[38;5;208m'
    PINK = '\033[38;5;213m'
    PURPLE = '\033[38;5;93m'
    GOLD = '\033[38;5;220m'
    SILVER = '\033[38;5;248m'
    WHITE = '\033[38;5;255m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

class APIConfig:
    TIKWM_URL = "https://www.tikwm.com/api"
    TIKTOK_API = "https://www.tiktok.com/api"
    TIMEOUT = 30
    MAX_RETRIES = 3

class DownloadConfig:
    MAX_VIDEOS = 1000
    BATCH_SIZE = 50
    CONCURRENT_DOWNLOADS = 3
    QUALITY = "best"