from config.cnfg import DIR_SAVE,file_name

class UserInteraction:
    def __init__(self):
        pass
    
    def get_url(self):
        return input("Enter url:")
        
    def get_format(self):
        return int(input("1-mp4\n2-mp3\n---\n"))
    
    def get_full_path(self):
        folder = input("Enter Folder name:")
        return f'{DIR_SAVE}\\{folder}\\{file_name}'
    
    def get_to_check(self):
        return int(input("Want to check any duplicated URL?\n1.YES\n2.NO\n"))
    