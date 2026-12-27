import webview, threading, os
from lib.venvutils import Venv
from pathlib import Path

if __name__ == '__main__':
    current_dir=Path(__file__).parent
    requirements_path=current_dir/'lib'/'requirements.txt'
    kumi_venv=Venv("kumi-dlp",requirements_path)
    kumi_venv.activate()
    from yt_dlp import YoutubeDL
    def downloadYT(URL):
        list_url=[URL]
        with YoutubeDL() as ydl:
            ydl.download(list_url)
    def thread_yt_dowload(URL):
        threading.Thread(target=downloadYT,args=URL)
    downloadYT("https://www.youtube.com/watch?v=jNQXAC9IVRw")
    webview.create_window('Kumi-dlp', 'index.html')
    webview.start(http_server=True)
