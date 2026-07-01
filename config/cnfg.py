import os
from dotenv import load_dotenv
load_dotenv()

DIR_SAVE = os.getenv("DIR_SAVE")
FFMPEG = os.getenv("FFMPEG")
file_name ='%(title)s.%(ext)s'
yt_base = 'https://www.youtube.com/watch?v='