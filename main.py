import os
import shutil
from datetime import datetime

class DownloadOrganizer:
    def __init__(self, download_dir):
        self.download_dir = download_dir

    def organize(self):
        for filename in os.listdir(self.download_dir):
            file_path = os.path.join(self.download_dir, filename)
            if os.path.isfile(file_path):
                file_type = self.get_file_type(filename)
                new_dir = os.path.join(self.download_dir, file_type)
                if not os.path.exists(new_dir):
                    os.makedirs(new_dir)
                shutil.move(file_path, new_dir)

    def get_file_type(self, filename):
        file_ext = os.path.splitext(filename)[1]
        if file_ext in ['.pdf', '.docx', '.doc', '.txt']:
            return 'Documents'
        elif file_ext in ['.jpg', '.png', '.gif', '.bmp']:
            return 'Images'
        elif file_ext in ['.mp3', '.wav', '.ogg']:
            return 'Audio'
        elif file_ext in ['.mp4', '.avi', '.mov']:
            return 'Videos'
        else:
            return 'Others'

def main():
    download_dir = '/Users/user/Downloads'
    organizer = DownloadOrganizer(download_dir)
    organizer.organize()

if __name__ == '__main__':
    main()

def get_current_date():
    return datetime.now().strftime('%Y-%m-%d')

def get_current_time():
    return datetime.now().strftime('%H:%M:%S')

def log_message(message):
    current_date = get_current_date()
    current_time = get_current_time()
    print(f'{current_date} {current_time}: {message}')

def test_organizer():
    test_download_dir = '/Users/user/TestDownloads'
    test_organizer = DownloadOrganizer(test_download_dir)
    test_organizer.organize()

log_message('Program started')
test_organizer()
log_message('Program finished')