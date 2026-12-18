import sysdeps as sysd
import appdeps as appd
import ftxtdeps as ftd
import importlib
import devtools

def appLoop():
    cmdLineRunning = True
    while cmdLineRunning:
        appList = appd.openList()
        appCmds = []

        ftd.Screen.CLEAR()
        print(f"{ftd.Style.RESET}{ftd.Style.BOLD}What app do you want to launch?{ftd.Style.RESET}")
        for index, (key, value) in enumerate(appList.items(), start = 1):
            print(f"{key}: {value}")
            appCmds.append(key)
        print("exit: Exit PythOS\n")

        
        appSelection = input("> ")
        if appSelection == "exit":
                cmdLineRunning = False
                print(f"{ftd.Fore.GREEN}PythOS has been shut down.{ftd.Style.RESET}")
        elif appSelection == "dev":
            ftd.Screen.CLEAR()
            devtools.console()    
        elif appSelection in appCmds:
            try:
                app = importlib.import_module(appSelection)
                app.appLoop()
            except Exception:
                sysd.stopCode("63-72-75-6E", "app_launch_error", f"The app '{appSelection}' could not be launched.")

        else:
            sysd.stopCode("63-72-75-6E", "cmd_unknown", "That command is not recognized. Please select a valid app from the list.")
    
    
if __name__ == "__main__":
    appLoop()