import webview, threading, os, sys, json
from lib.venvutils import Venv
from pathlib import Path
class Downloader:
    def __init__(self):
        self._current_dir=Path(__file__).parent
        requirements_path=self._current_dir/'lib'
        self._kumi_venv=Venv("kumi-dlp",requirements_path)
        self._kumi_venv.activate()
    def downloadYT(self,URL,export_loc,browser):
        from yt_dlp import YoutubeDL
        BROWSERS = {
            "firefox": "firefox",
            "chrome": "chrome",
            "google chrome": "chrome",
            "chromium": "chromium",
            "brave": "brave",
            "opera": "opera",
            "vivaldi": "vivaldi",
            "whale": "whale",
            "safari": "safari",
            "best browser":"firefox"
        }
        EXPORTS={
            "downloads":Path.home() / "Downloads",
            "cwd":Path.cwd()

        }
        options = {
            "cookiesfrombrowser": (BROWSERS.get(browser.lower()) if browser.lower() in BROWSERS else "firefox",), #ah yes the firefox hardcode
            "paths": {"home": str(EXPORTS[export_loc])},
        }
        with YoutubeDL(options) as ydl:
            ydl.download([URL])

if __name__ == '__main__':
    data_home = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    user_downloads_folder=Path.home()/"Downloads"#why is download capital? Don't ask me!
    kumi_dir = data_home / "kumidlp"
    kumi_dir.mkdir(parents=True, exist_ok=True)
    config_dir=kumi_dir/"confs"
    config_dir.mkdir(parents=True, exist_ok=True)#IK its redundant, chill
    #seriously.
    #if you fork to fix this.
    #if it works, it works
    CONFILES={
        "downloads":{
            "path":config_dir/"downloader.json",
            "default":{
                "Cookies":"from_browser",
                "Export_loc":"downloads",
                "browser":"firefox",#Firefox <3
                "easter":"egg"
            }
        },
        "appearance":{
            "path":config_dir/"appearance.json",
            "default":{
                "theme":"purpleNightDark",
                "easter":"egg"
            }
        }
    }
    for conf_file in CONFILES:
        if not CONFILES[conf_file]["path"].exists():
            with open (CONFILES[conf_file]["path"],"w",encoding="utf-8") as f:
                json.dump(CONFILES[conf_file]["default"],f)
    def readConf(config,key):
        with open (CONFILES[config]["path"],"r",encoding="utf-8") as f:
            read=json.load(f)
            return read[key] if key in read else CONFILES[config]["default"]#emergency fallback :3
    def writeConf(config,key,val):
        with open (CONFILES[config]["path"],"r",encoding="utf-8") as f:
            conf_tmp=json.load(f)
        with open (CONFILES[config]["path"],"w",encoding="utf-8") as f:
            conf_tmp[key]=val
            json.dump(conf_tmp,f)
    
    workingDir=Path.cwd()
    video_DL_path=Path.cwd()/"output"
    kumi_dl=Downloader()
    application=webview.create_window('Kumi-dlp', 'index.html')
    application.expose(kumi_dl.downloadYT, readConf, writeConf)#expose functions
    webview.start(http_server=True)
