import os,subprocess,sys
from pathlib import Path
class Venv:
    def __init__(self,venvpath,requirements_path):
        base = Path.home() / ".local" / "share" / "venvutils"
        venv_dir = base / venvpath
        self.venv_python = venv_dir / "bin" / "python"
        if not venv_dir.exists():
            subprocess.run([sys.executable,"-m","venv",venv_dir,"--system-site-packages"])
        subprocess.run([self.venv_python,"-m","pip","install","-r",requirements_path])
    def activate(self):
        if sys.prefix == sys.base_prefix:
            print("activating venv.")
            os.execv(self.venv_python, [self.venv_python] + sys.argv)