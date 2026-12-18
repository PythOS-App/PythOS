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

    def load(self) -> None:
        #Loads data from the JSON file or initialises an empty list.
        if os.path.exists(self.filepath):
            with open(self.filepath, "r", encoding="utf-8") as f:
                try:
                    self.data = json.load(f)
                except json.JSONDecodeError:
                    self.data = []
        else:
            self.data = []

    def save(self) -> None:
        #Saves the current state back to the JSON file.#
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=4)

    def _find_entry(self, identifier: str) -> Optional[dict]:
        #Helper method to find an entry by its unique identifier.
        for entry in self.data:
            if entry.get("identifier") == identifier:
                return entry
        return None

    def _infer_datatype(self, value: Any) -> str:
        #Intelligently detects the datatype string based on the Python value.
        if isinstance(value, bool):
            return "bool"
        if isinstance(value, int):
            return "int"
        if isinstance(value, float):
            return "float"
        if isinstance(value, (list, tuple)):
            return "list"
        if isinstance(value, dict):
            return "dict"
        return "str"  # Defaults to string for text or anything else

    def add_entry(
        self,
        identifier: str,
        friendly_name: str,
        state: Any,
        modifiable: bool = True,
    ) -> bool:
        #Adds a new entry and infers the datatype automatically.
        if self._find_entry(identifier):
            print(f"Error: Identifier '{identifier}' already exists.")
            return False

        new_entry = {
            "identifier": identifier,
            "friendlyName": friendly_name,
            "state": state,
            "datatype": self._infer_datatype(state),
            "modifiable": modifiable,
        }
        self.data.append(new_entry)
        self.save()
        return True

    def update_state(self, identifier: str, new_state: Any) -> bool:
        #Updates the state and re-evaluates the datatype dynamically.
        entry = self._find_entry(identifier)
        if entry:
            entry["state"] = new_state
            entry["datatype"] = self._infer_datatype(new_state)
            self.save()
            return True
        print(f"Error: Identifier '{identifier}' not found.")
        return False

    def remove_entry(self, identifier: str) -> bool:
        #Removes an entry by its identifier.#
        entry = self._find_entry(identifier)
        if entry:
            self.data.remove(entry)
            self.save()
            return True
        print(f"Error: Identifier '{identifier}' not found.")
        return False

    def get_entry(self, identifier: str) -> Optional[dict]:
        #Retrieves a specific entry by its identifier.#
        return self._find_entry(identifier)
