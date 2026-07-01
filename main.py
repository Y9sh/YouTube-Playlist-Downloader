from src.downloader import YTdownloader
from src.interaction import UserInteraction

def main():
    usi = UserInteraction()
    ytd = YTdownloader()
    
    url = usi.get_url()
    format_download = usi.get_format()
    ytd.run_downloader(url,format_download)


if __name__ == "__main__":
    main()