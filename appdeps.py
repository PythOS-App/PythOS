import json
import os
import logdeps as log

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
log.addEntry(0, "appdeps", f"Base directory for appdeps set to: {BASE_DIR}")
#BASE_DIR = os.path.join('C:\Users\s1089491\OneDrive - Haileybury\PythOS')
filePath = os.path.join(BASE_DIR, 'applist.json')
log.addEntry(0, "appdeps", f"App list file path set to: {filePath}")
#filePath = r'C:\Users\s1089491\OneDrive - Haileybury\PythOS\applist.json'
data = {}
appList = {}
log.addEntry(0, "appdeps", "App list initialized as empty dictionary.")

def openList():
    with open(filePath, 'r', encoding='utf-8') as file:
        # Load the JSON data into a Python variable
        appList = json.load(file)
    if appList == {} or appList == None:
        log.addEntry(2, "appdeps", "App list is empty or None. Initializing with default values.")
        saveList({"settings": "PythOS Settings", "appinst": "PythOS App Installer"})
        return {"settings": "PythOS Settings", "appinst": "PythOS App Installer"}
    else:
        return appList

def saveList(data=appList):
    with open(filePath, "w") as file:
        log.addEntry(0, "appdeps", f"Saving app list to {filePath}")
        json.dump(data, file, indent=4)

def addApp(cmd, description):
    log.addEntry(1, "appdeps", f"Adding app: {cmd} with description: {description}")
    appList = openList()
    appList[cmd] = description
    
def delApp(cmd):
    try:
        log.addEntry(1, "appdeps", f"Deleting app: {cmd}")
        appList = openList()
        del appList[cmd]
    except:
        log.addEntry(3, "appdeps", f"Attempted to delete non-existent app: {cmd}")

def modifyApp(cmd, description):
    log.addEntry(1, "appdeps", f"Modifying app: {cmd} with new description: {description}")
    delApp(cmd)
    addApp(cmd, description)


