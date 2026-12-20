
try:
    import time
except ImportError:
    print("Error: The 'time' module is required but could not be imported.")
    exit(1)

try:
    from pathlib import Path
except ImportError:
    print("Error: The 'pathlib' module is required but could not be imported.")
    exit(1)

try:
    import logdeps as log
except ImportError:
    print("Error: The 'logdeps' module is required but could not be imported.")
    exit(1)

def checkImports(module_name):
    try:
        __import__(module_name)
        log.addEntry(0, "launch", f"Module '{module_name}' imported successfully.")
    except ImportError:
        log.addEntry(4, "launch", f"Module '{module_name}' could not be imported.")
        failedImports.append(module_name)
failedImports = []

def appLoop():

    print("\x1b[3J\x1b[2J\x1b[H", end="", flush=True) # Clear the screen and move the cursor to the top-left corner

    # Hide cursor
    print("\x1b[?25l", end="", flush=True)

    try:
        for i in range(18 + 1):
            percent = i / 18
            filled = int(40  * percent)
            
            # Build bar with ANSI green (\x1b[32m) and reset (\x1b[0m)
            bar = f"\x1b[32m{'█' * filled}\x1b[0m{'-' * (40 - filled)}"
            
            # \r moves cursor to start of line; \x1b[K clears from cursor to end of line
            print(f"\r\x1b[KImporting modules: [{bar}] {percent * 100:.0f}% | {i}/18", end="", flush=True)

            if i == 0:
                checkImports("about")
            if i == 1:
                checkImports("anilib")
            elif i == 2:
                checkImports("appdeps")
            elif i == 3:
                checkImports("appinst")
            elif i == 4:
                checkImports("devtools")
            elif i == 5:
                checkImports("filemgmt")
            elif i == 6:
                checkImports("ftxtdeps")
            elif i == 7:
                checkImports("kbdhndlr")
            elif i == 8:
                checkImports("logdeps")
            elif i == 9:
                checkImports("pcli")
            elif i == 10:
                checkImports("seteditd")
            elif i == 11:
                if not Path("settings.json").exists():
                    failedImports.append("settings.json")
                    log.addEntry(4, "launch", "File 'settings.json' could not be found.")
                else:
                    log.addEntry(0, "launch", "File 'settings.json' found successfully.")
            elif i == 12:
                checkImports("settings")
            elif i == 13:
                checkImports("simpsymb")
            elif i == 14:
                checkImports("smathlib")
            elif i == 15:
                checkImports("sysdeps")
            elif i == 16:
                checkImports("syslang")
            elif i == 17:
                if not Path("sysver.txt").exists():
                    failedImports.append("sysver.txt")
                    log.addEntry(4, "launch", "File 'sysver.txt' could not be found.")
                else:
                    log.addEntry(0, "launch", "File 'sysver.txt' found successfully.")
            elif i == 18:
                checkImports("templates")
            



            time.sleep(0.05)  # Simulate work
    finally:
        # Always restore cursor and move to a new line
        print("\x1b[?25h\n", end="", flush=True)   

    if not failedImports == []:
        print("\n\x1b[31mThe following modules/files could not be imported or found. You may need to reinstall PythOS:\x1b[0m")
        for module in failedImports:
            print(f"- {module}")
        log.addEntry(4, "launch", f"Failed imports/files: {', '.join(failedImports)}")
        exit(1)
    else:
        print("\n\x1b[32mAll modules imported successfully!\x1b[0m")
        log.addEntry(1, "launch", "All modules imported successfully.")

    time.sleep(1)  # Pause for a moment before proceeding
    import ftxtdeps as ftd
    ftd.Screen.CLEAR()

    import filemgmt
    settings = filemgmt.Settings()
    username = settings.get_entry("sys.usernamea").get("state")

    if username == None or username == "":
        log.addEntry(4, "launch", "No username found in settings.json.")
        print(f"{ftd.Fore.RED}Error: No username found in settings. Please set a username in settings.json.{ftd.Style.RESET}")
        exit(1)

    print(f"{ftd.Style.BOLD}Welcome, {username}!{ftd.Style.NORMAL}")
    time.sleep(2)
    if settings.get_entry("pgui.autorun").get("state") and settings.get_entry("pgui.activated").get("state"):
        log.addEntry(1, "launch", "Launching PythOS GUI as per settings.")
        import pgui
        pgui.start()
    else:
        log.addEntry(1, "launch", "Launching PythOS CLI as per settings.")
        import pcli
        pcli.appLoop()

if __name__ == "__main__":
    appLoop()