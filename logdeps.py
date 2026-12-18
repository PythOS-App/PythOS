import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
filePath = os.path.join(BASE_DIR, 'pythoslog.json')

data = {}
log = {}

def openLog():
    try:
        with open(filePath, 'r', encoding='utf-8') as file:
            # Load the JSON data into a Python variable
            appList = json.load(file)
            return appList
    except FileNotFoundError:
        # If the file doesn't exist, create it with an empty dictionary
        with open(filePath, 'w', encoding='utf-8') as file:
            json.dump({}, file)
        return {}
    except json.decoder.JSONDecodeError:
        # If the file is corrupted or not valid JSON, reset it to an empty dictionary
        with open(filePath, 'w', encoding='utf-8') as file:
            json.dump({}, file)
        return {}

def saveLog():
    with open(filePath, "w") as file:
        json.dump(data, file, indent=4)
    openLog()

def addEntry(cmd, description):
    log[cmd] = description
    saveLog()

openLog()