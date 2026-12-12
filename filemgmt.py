import json
import os
from typing import Any, List, Optional

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class App:
    def __init__(self, filePath: str = os.path.join(BASE_DIR, 'applist.json')):
        self.filePath = filePath
        self.appList = {}
        self.readList()

    def readList(self):
        default_apps = {
            "exit": "Exit PythOS",
            "settings": "PythOS Settings",
            "appinst": "PythOS App Installer"
        }
        
        if os.path.exists(self.filePath):
            with open(self.filePath, 'r', encoding='utf-8') as file:
                try:
                    self.appList = json.load(file)
                except json.JSONDecodeError:
                    self.appList = {}

        if not self.appList:
            self.appList = default_apps
            self.saveList()
            
        return self.appList

    def saveList(self, data: Optional[dict] = None):
        if data is not None:
            self.appList = data
        with open(self.filePath, "w", encoding="utf-8") as file:
            json.dump(self.appList, file, indent=4)

    def addApp(self, cmd: str, description: str):
        self.appList[cmd] = description
        self.saveList()
        
    def delApp(self, cmd: str):
        if cmd in self.appList:
            del self.appList[cmd]
            self.saveList()

    def modifyApp(self, cmd: str, description: str):
        self.addApp(cmd, description)


class Settings:
    def __init__(self, filepath: str = os.path.join(BASE_DIR, "settings.json")):
        # Initialises the manager and loads the JSON file.
        self.filepath = filepath
        self.data: List[dict] = []
        self.load()

    # ... (rest of your Settings class remains unchanged)
