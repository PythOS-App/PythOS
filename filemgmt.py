import json
import os
from typing import Any, List, Optional
import logdeps as log

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
log.addEntry(0, "filemgmt", f"Base directory for filemgmt set to: {BASE_DIR}")

class App:
    def __init__(self, filePath: str = os.path.join(BASE_DIR, 'applist.json')):
        log.addEntry(0, "filemgmt", f"App manager initialized with file path: {filePath}")
        self.filePath = filePath
        self.appList = {}
        self.readList()

    def readList(self):
        log.addEntry(0, "filemgmt", f"Reading app list from: {self.filePath}")
        default_apps = {
            "exit": "Exit PythOS",
            "settings": "PythOS Settings",
            "appinst": "PythOS App Installer"
        }
        
        if os.path.exists(self.filePath):
            with open(self.filePath, 'r', encoding='utf-8') as file:
                try:
                    log.addEntry(0, "filemgmt", f"App list loaded successfully from: {self.filePath}")
                    self.appList = json.load(file)
                except json.JSONDecodeError:
                    log.addEntry(2, "filemgmt", f"JSON decode error while reading app list from: {self.filePath}. Initializing with default apps.")
                    self.appList = {}

        if not self.appList:
            log.addEntry(2, "filemgmt", f"App list is empty or None. Initializing with default apps.")
            self.appList = default_apps
            self.saveList()
            
        return self.appList

    def saveList(self, data: Optional[dict] = None):
        if data is not None:
            log.addEntry(0, "filemgmt", f"Saving provided app list to: {self.filePath}")
            self.appList = data
        with open(self.filePath, "w", encoding="utf-8") as file:
            log.addEntry(0, "filemgmt", f"App list saved successfully to: {self.filePath}")
            json.dump(self.appList, file, indent=4)

    def addApp(self, cmd: str, description: str):
        log.addEntry(1, "filemgmt", f"Adding app: {cmd} with description: {description}")
        self.appList[cmd] = description
        self.saveList()
        
    def delApp(self, cmd: str):
        log.addEntry(1, "filemgmt", f"Deleting app: {cmd}")
        if cmd in self.appList:
            del self.appList[cmd]
            self.saveList()

    def modifyApp(self, cmd: str, description: str):
        log.addEntry(1, "filemgmt", f"Modifying app: {cmd} with new description: {description}")
        self.addApp(cmd, description)


class Settings:
    def __init__(self, filepath: str = os.path.join(BASE_DIR, "settings.json")):
        # Initialises the manager and loads the JSON file.
        log.addEntry(0, "filemgmt", f"Settings manager initialized with file path: {filepath}")
        self.filepath = filepath
        self.data: List[dict] = []
        self.load()

    def load(self) -> None:
        #Loads data from the JSON file or initialises an empty list.
        if os.path.exists(self.filepath):
            with open(self.filepath, "r", encoding="utf-8") as f:
                try:
                    log.addEntry(0, "filemgmt", f"Settings loaded successfully from: {self.filepath}")
                    self.data = json.load(f)
                except json.JSONDecodeError:
                    log.addEntry(2, "filemgmt", f"JSON decode error while reading settings from: {self.filepath}. Initializing with empty settings.")
                    self.data = []
        else:
            self.data = []

    def save(self) -> None:
        #Saves the current state back to the JSON file.#
        with open(self.filepath, "w", encoding="utf-8") as f:
            log.addEntry(0, "filemgmt", f"Settings saved successfully to: {self.filepath}")
            json.dump(self.data, f, indent=4)

    def _find_entry(self, identifier: str) -> Optional[dict]:
        #Helper method to find an entry by its unique identifier.
        for entry in self.data:
            log.addEntry(0, "filemgmt", f"Searching for entry with identifier: {identifier}")
            if entry.get("identifier") == identifier:
                log.addEntry(0, "filemgmt", f"Entry found for identifier: {identifier}")
                return entry
        log.addEntry(2, "filemgmt", f"No entry found for identifier: {identifier}")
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
            log.addEntry(2, "filemgmt", f"Attempted to add entry with existing identifier: {identifier}")
            print(f"Error: Identifier '{identifier}' already exists.")
            return False

        new_entry = {
            "identifier": identifier,
            "friendlyName": friendly_name,
            "state": state,
            "datatype": self._infer_datatype(state),
            "modifiable": modifiable,
        }
        log.addEntry(0, "filemgmt", f"Adding new entry: {new_entry}")
        self.data.append(new_entry)
        log.addEntry(0, "filemgmt", f"New entry added successfully: {new_entry}")
        self.save()
        return True

    def update_state(self, identifier: str, new_state: Any) -> bool:
        #Updates the state and re-evaluates the datatype dynamically.
        entry = self._find_entry(identifier)
        if entry:
            log.addEntry(0, "filemgmt", f"Updating state for identifier: {identifier} to new state: {new_state}")
            entry["state"] = new_state
            entry["datatype"] = self._infer_datatype(new_state)
            self.save()
            return True
        log.addEntry(2, "filemgmt", f"Attempted to update state for non-existent entry: {identifier}")
        print(f"Error: Identifier '{identifier}' not found.")
        return False

    def remove_entry(self, identifier: str) -> bool:
        #Removes an entry by its identifier.#
        entry = self._find_entry(identifier)
        if entry:
            log.addEntry(0, "filemgmt", f"Removing entry with identifier: {identifier}")
            self.data.remove(entry)
            self.save()
            return True
        log.addEntry(2, "filemgmt", f"Attempted to remove non-existent entry: {identifier}")
        print(f"Error: Identifier '{identifier}' not found.")
        return False

    def get_entry(self, identifier: str) -> Optional[dict]:
        #Retrieves a specific entry by its identifier.#
        log.addEntry(0, "filemgmt", f"Retrieving entry with identifier: {identifier}")
        return self._find_entry(identifier)
