import os
import pathlib
import json
import traceback
from pathlib import Path

appdataDir = pathlib.Path(os.environ["APPDATA"]) / "PlanCo2FileManager"
appdataDir.mkdir(exist_ok=True)

settingsFile = appdataDir / "app_data.json"

default_settings = {
    "paths": {
        "ovldata":     "C:\\Program Files (x86)\\Steam\\steamapps\\common\\Planet Coaster 2\\Win64\\ovldata",
        "config_local": "%LOCALAPPDATA%\\Frontier Developments\\Planet Coaster 2\\Config_Local",
        "config":       "%USERPROFILE%\\Saved Games\\Frontier Developments\\Planet Coaster 2\\",
    }
}

class Settings(dict):

    def __init__(self):
        self.loadSettings()
    
    def loadSettings(self):
        traceback.print_stack()
        if not settingsFile.exists():
            print("á")
            self.update(default_settings)
            self.saveSettings()
        else:
            print("b")
            with open(settingsFile,"r") as f:
                self.update(json.load(f))
        
    def saveSettings(self):
        with open(settingsFile,"w") as f:
            json.dump(dict(self),f)

settings = Settings()