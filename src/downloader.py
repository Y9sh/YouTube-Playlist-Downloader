import yt_dlp
from config.cnfg import yt_base,FFMPEG
from src.interaction import UserInteraction
import json 

class YTdownloader(UserInteraction):
    def __init__(self):
        #super().__init__()
        self.cache = set()
        self.non_duplicate = []
        self.save_cache = set()
        
    def run_downloader(self,url,formats):
        self.read_file()
        check_url = self.get_to_check()
        if check_url == 1:
            self.check_duplicate_url(url)
            if self.non_duplicate != []:
                format_choice = self.convert_to(formats)
            else:
                raise IndexError("No available video to downloads")

            ytl = dict(format_choice)
            ytl['progress_hooks'] = [self.hook]
            with yt_dlp.YoutubeDL(ytl) as ydl:
                try:
                    ydl.download(self.non_duplicate)
                except yt_dlp.utils.DownloadError as te:
                    print(f"Downloads error, store in cache url: {te}")
        elif check_url == 2: 
            print("Bypass duplications check")
            format_choice = self.convert_to(formats)
            ytl = dict(format_choice)
            ytl['progress_hooks'] = [self.hook]
            with yt_dlp.YoutubeDL(ytl) as ydl:
                try:
                    ydl.download(url)
                except yt_dlp.utils.DownloadError as te:
                    print(f"Downloads error, store in cache url: {te}")
        else:
            raise ValueError("Not valid choice")
        
    def check_duplicate_url(self,url):
        meta_opts = {'quiet':True,'no_warnings':True}
        print("Gather playlist metadata...")
        with yt_dlp.YoutubeDL(meta_opts) as y_meta:
            info = y_meta.extract_info(url,download=False)
            
        entries = info['entries']
        
        for e in entries:
            vid_id = e.get('id')
            url_vid = f"{yt_base}{vid_id}"
        
            if url_vid not in self.cache:
                print("NON DUPLICATE:",url_vid)
                print(type(url_vid))
                self.non_duplicate.append(url_vid)
            else:
                print("DUPLICATED:",url_vid)

    def save_to_file(self, data, file_name):
        with open(file_name, 'a', encoding='utf-8') as w:
            if isinstance(data, list):
                for i in data:
                    print("save from list")
                    w.write(json.dumps({"url":i}) + "\n")
            else:
                print("Save single")
                w.write(json.dumps(data) + "\n")
    
    def read_file(self):
        print("Loading...")
        with open("logs/cache_url.jsonl", 'r') as r:
            for read in r:
                dict_cache = json.loads(read)
                self.cache.add(dict_cache['url'])
            #print("Done Read",self.cache)
                                
    def hook(self,d):        
        if d['status'] == 'finished':
            vid_id = d.get('info_dict',{}).get('id')
            
            if not vid_id:
                return 
            if vid_id in self.save_cache:
                return
            
            self.save_cache.add(vid_id)
            print("Success:",vid_id)
            yt_url = f"{yt_base}{vid_id}"
            self.save_to_file([yt_url],"logs/cache_url.jsonl")
            
        elif d['status'] == 'error':
            print("Failed:",d.get('info_dict', {}).get('id'))
            
    def convert_to(self,formats):
        if formats == 1:
            print("MP4 download")
            return {
                'format': 'bestvideo[height<=720]+bestaudio/best',         
                'outtmpl': self.get_full_path(),
                'merge_output_format': 'mp4',                 
                'quiet': False,                              
                'noplaylist': False,                            
                'ffmpeg_location':FFMPEG,
                'ignoreerrors':True,
                'sleep_interval':15,
                'max_sleep_interval':45,
                'sleep_requests':1,
                'limit_rate':'10M',
            }
        elif formats == 2:
            print("MP3 download")
            return {
                'format': 'bestaudio/best',         
                'outtmpl': self.get_full_path(),
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',  # Options: 128, 192, 256, 320 kbps
                }],                 
                'quiet': True,                              
                'noplaylist': False,                            
                'ffmpeg_location':FFMPEG,
                'ignoreerrors':True,
                'sleep_interval':5,
                'max_sleep_interval':15,
                'sleep_requests':1,
                'limit_rate':'2M',
            }
        else:
            # why? if not using raise, the donwload will continue using default settings
            raise ValueError("Invalid choice")