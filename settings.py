import ftxtdeps as ftd
import ftxtdeps as ftd
import json
import sysdeps as sysd
import re # regular expressions
import syslang
import os
import logdeps as log


# Dynamically gets the exact directory where syslang.py is located
script_dir = os.path.dirname(os.path.abspath(__file__))
settingsPath = os.path.join(script_dir, "settings.json")
sysver_path = os.path.join(script_dir, "sysver.txt")




def appInfo():
    return "PythOS Settings"

def importSettings():
    with open(settingsPath, "r", encoding="utf-8") as file:
        appList = json.load(file)
        log.addEntry(0, "settings", f"Settings imported successfully from {settingsPath}")
        return appList

# 1. Added 'data' as an argument here
def writeSettings(data):
    file_path = settingsPath
    temp_file = file_path + ".tmp"
    
    
    try:
        # 1. Write data to a temporary file first
        with open(temp_file, 'w') as file:
            log.addEntry(0, "settings", f"Writing settings to temporary file: {temp_file}")
            json.dump(data, file, indent=4)
            
        # 2. Safely replace the old file with the new one
        # This operation is atomic—if the system crashes, your old file is untouched!
        log.addEntry(0, "settings", f"Replacing old settings file with new one: {file_path}")
        os.replace(temp_file, file_path)
        
    except Exception as e:
        log.addEntry(3, "settings", f"Error saving settings: {type(e).__name__}: {e}")
        print(f"Error saving settings: {type(e).__name__}: {e}")
        # Clean up the temp file if it was created
        if os.path.exists(temp_file):
            log.addEntry(0, "settings", f"Removing temporary file due to error: {temp_file}")
            os.remove(temp_file)

def appLoop():
    with open(sysver_path, "r", encoding="utf-8") as file:
        sysver = file.read()

    settingsList = importSettings()
    log.addEntry(0, "settings", f"Settings initialized with {len(settingsList)} entries.")

    running = True
    while running:
        
        ftd.Screen.CLEAR()
        print(f"{ftd.Style.BOLD}PythOS Settings {ftd.Style.NORMAL + ftd.Style.DIM}Version: {sysver}{ftd.Style.NORMAL}")
        print("You can change the following settings:")
        
        for index, setting in enumerate(settingsList, start=1):
            print(f"{index}. {setting['friendlyName']}")
        print(f"{len(settingsList) + 1}. Exit")

        choice = input("\nSelect a setting by number to change it: ").strip()

        try:
            choice_num = int(choice)
            
            if choice_num == len(settingsList) + 1:
                print("Exiting settings menu.")
                log.addEntry(0, "settings", "Exiting settings menu.")
                # 2. Passed settingsList here
                writeSettings(settingsList)
                running = False
                break
            
            elif 1 <= choice_num <= len(settingsList):
                selected_setting = settingsList[choice_num - 1]
                
                print(f"\nYou selected: {selected_setting['friendlyName']}")
                print(f"Current Value: {selected_setting['state']}")
                
                if selected_setting['identifier'] == "sys.language":
                    # This directly modifies selected_setting in memory automatically!
                    syslang.setLang(selected_setting)
                else:
                    new_value = input("Enter new value: ")
                    if selected_setting['datatype'] == "bool":
                        selected_setting['state'] = new_value.lower() in ['true', '1', 'yes']
                    else:
                        selected_setting['state'] = new_value
                        
                
                # 3. Passed settingsList here too
                log.addEntry(0, "settings", f"Updating setting: {selected_setting['friendlyName']}")
                if selected_setting['identifier'] == "sys.usernamea":
                    if new_value == "":
                        log.addEntry(3, "settings", "Attempted to set empty username. Change not saved.")
                        input(f"\n{ftd.Fore.YELLOW}{ftd.Style.BOLD}Username cannot be empty! Your input was not saved.{ftd.Style.RESET}\nPress Enter to continue...")
                    else:
                        writeSettings(settingsList)
                        log.addEntry(1, "settings", f"Setting updated successfully: {selected_setting['friendlyName']}")
                        input(f"""\n{ftd.Fore.GREEN}{ftd.Style.BOLD}Updated successfully!{ftd.Style.RESET}\nPress Enter to continue...""")
                else:
                    writeSettings(settingsList)
                    log.addEntry(1, "settings", f"Setting updated successfully: {selected_setting['friendlyName']}")
                    input(f"""\n{ftd.Fore.GREEN}{ftd.Style.BOLD}Updated successfully!{ftd.Style.RESET}\nPress Enter to continue...""")
                
            else:
                print(f"{ftd.Fore.RED + ftd.Style.BOLD}Invalid choice. Please pick a number from the list.{ftd.Style.RESET}")
            
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    appLoop()
