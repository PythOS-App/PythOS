import json
import os
from typing import Any, List, Optional
import logdeps as log


class ConfigManager:

    def __init__(self, filepath: str):
        # Initialises the manager and loads the JSON file.
        log.addEntry(0, "seteditd", f"ConfigManager initialized with file path: {filepath}")
        self.filepath = filepath
        self.data: List[dict] = []
        self.load()

    def load(self) -> None:
        # Loads data from the JSON file or initialises an empty list if the file doesn't exist.
        if os.path.exists(self.filepath):
            with open(self.filepath, "r", encoding="utf-8") as f:
                try:
                    log.addEntry(0, "seteditd", f"Config data loaded successfully from: {self.filepath}")
                    self.data = json.load(f)
                except json.JSONDecodeError:
                    log.addEntry(2, "seteditd", f"JSON decode error while reading config data from: {self.filepath}. Initializing with empty data.")
                    self.data = []
        else:
            log.addEntry(2, "seteditd", f"Config file does not exist at: {self.filepath}. Initializing with empty data.")
            self.data = []

    def save(self) -> None:
        # Saves the current state back to the JSON file. 
        with open(self.filepath, "w", encoding="utf-8") as f:
            log.addEntry(0, "seteditd", f"Config data saved successfully to: {self.filepath}")
            json.dump(self.data, f, indent=4)

    def _find_entry(self, identifier: str) -> Optional[dict]:
        # Helper method to find an entry by its unique identifier.
        for entry in self.data:
            log.addEntry(0, "seteditd", f"Searching for entry with identifier: {identifier}")
            if entry.get("identifier") == identifier:
                log.addEntry(0, "seteditd", f"Entry found for identifier: {identifier}")
                return entry
        log.addEntry(2, "seteditd", f"Entry not found for identifier: {identifier}")
        return None

    def add_entry(
        self,
        identifier: str,
        friendly_name: str,
        state: Any,
        datatype: str,
        modifiable: bool = True,
    ) -> bool:
        """Adds a new entry if the identifier does not already exist."""
        if self._find_entry(identifier):
            print(f"Error: Identifier '{identifier}' already exists.")
            return False

        new_entry = {
            "identifier": identifier,
            "friendlyName": friendly_name,
            "state": state,
            "datatype": datatype,
            "modifiable": modifiable,
        }
        log.addEntry(0, "seteditd", f"Adding new entry: {new_entry}")
        self.data.append(new_entry)
        self.save()
        log.addEntry(0, "seteditd", f"New entry added successfully: {new_entry}")
        return True

    def remove_entry(self, identifier: str) -> bool:
        # Removes an entry by its identifier.
        entry = self._find_entry(identifier)
        if entry:
            log.addEntry(0, "seteditd", f"Removing entry with identifier: {identifier}")
            self.data.remove(entry)
            self.save()
            return True
        log.addEntry(2, "seteditd", f"Attempted to remove non-existent entry: {identifier}")
        print(f"Error: Identifier '{identifier}' not found.")
        return False

    def update_state(self, identifier: str, new_state: Any) -> bool:
        # Updates only the 'state' value of a specific identifier.
        entry = self._find_entry(identifier)
        if entry:
            log.addEntry(0, "seteditd", f"Updating state for identifier: {identifier} to new state: {new_state}")
            entry["state"] = new_state
            self.save()
            return True
        log.addEntry(2, "seteditd", f"Attempted to update state for non-existent entry: {identifier}")
        print(f"Error: Identifier '{identifier}' not found.")
        return False

    def get_entry(self, identifier: str) -> Optional[dict]:
        # Retrieves a specific entry by its identifier.
        log.addEntry(0, "seteditd", f"Retrieving entry with identifier: {identifier}")
        return self._find_entry(identifier)
