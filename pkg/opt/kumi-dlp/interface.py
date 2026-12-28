import webview, threading, os, sys
from lib.venvutils import Venv
from pathlib import Path
class Downloader:
    def __init__(self):
        self._current_dir=Path(__file__).parent
        requirements_path=self._current_dir/'lib'/'requirements.txt'
        self._kumi_venv=Venv("kumi-dlp",requirements_path)
        self._kumi_venv.activate()
    def downloadYT(URL):
        from yt_dlp import YoutubeDL
        with YoutubeDL() as ydl:
            ydl.download([URL])

if __name__ == '__main__':
    workingDir=Path.cwd()
    kumi_dl=Downloader()
    application=webview.create_window('Kumi-dlp', 'index.html')
    application.expose(kumi_dl.downloadYT) #expose the yt download function.
    webview.start(http_server=True)
