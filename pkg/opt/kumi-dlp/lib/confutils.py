import os,sys,json
from pathlib import Path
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
        },
        "force_overwrite":False
    },
    "appearance":{
        "path":config_dir/"appearance.json",
        "default":{
            "theme":"purpleNightDark",
            "easter":"egg"
        },
        "force_overwrite":False
    },
    "sizes":{ #hidden from the user
        "path":config_dir/"sizes.json",
        "default":{
            "xmin":864,
            "ymin":648,
            "xdef":864,
            "ydef":648
        },
        "force_overwrite":True
    }
}
for conf_file in CONFILES:
    if not CONFILES[conf_file]["path"].exists() or CONFILES[conf_file]["force_overwrite"]:
        with open (CONFILES[conf_file]["path"],"w",encoding="utf-8") as f:
            json.dump(CONFILES[conf_file]["default"],f)
def readConf(config,key):
    with open (CONFILES[config]["path"],"r",encoding="utf-8") as f:
        read=json.load(f)
        return read[key] if key in read else CONFILES[config]["default"][key]#emergency fallback :3
def writeConf(config,key,val):
    with open (CONFILES[config]["path"],"r",encoding="utf-8") as f:
        conf_tmp=json.load(f)
    with open (CONFILES[config]["path"],"w",encoding="utf-8") as f:
        conf_tmp[key]=val
        json.dump(conf_tmp,f)