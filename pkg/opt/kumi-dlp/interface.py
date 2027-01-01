import webview, json
from lib.venvutils import Venv
from lib.confutils import readConf,writeConf,CONFILES
from pathlib import Path
class MysteriousError(Exception):
    """A mysterious error"""
class Downloader:
    def __init__(self):
        self._current_dir=Path(__file__).parent
        requirements_path=self._current_dir/'lib'
        self._kumi_venv=Venv("kumi-dlp",requirements_path)
        self._kumi_venv.activate()
    def downloadYT(self,URL,export_loc,browser):
        from yt_dlp import YoutubeDL
        BROWSERS = {
            "firefox": ("firefox",),
            "chrome": ("chrome",),
            "google chrome": ("chrome",),
            "chromium": ("chromium",),
            "brave": ("brave",),
            "opera": ("opera",),
            "vivaldi": ("vivaldi",),
            "whale": ("whale",),
            "safari": ("safari",),
            "best browser":("firefox",),
        }
        EXPORTS={
            "downloads":Path.home() / "Downloads",
            "cwd":Path.cwd()

        }
        options = {
            "cookiesfrombrowser": BROWSERS.get(browser.lower()) if browser.lower() in BROWSERS else ("firefox",), #ah yes the firefox hardcode
            "paths": {"home": str(EXPORTS[export_loc])},
        }
        with YoutubeDL(options) as ydl:
            ydl.download([URL])
def openConfig(page):
    if page in CONFILES:
        configManager=webview.create_window('Kumi-dlp config', f'config.html?conf={page}',width=640,height=360,resizable=False)
        configManager.expose(readConf, writeConf)
    else:
        raise MysteriousError("not a valid configuration page")
    

if __name__ == '__main__':
    workingDir=Path.cwd()
    video_DL_path=Path.cwd()/"output"
    kumi_dl=Downloader()
    application=webview.create_window('Kumi-dlp', 'index.html',width=readConf("sizes","xdef"),height=readConf("sizes","ydef"), min_size=(readConf("sizes","xmin"),readConf("sizes","ymin")))
    application.expose(kumi_dl.downloadYT, readConf, writeConf, openConfig)#expose functions
    webview.start(http_server=True)