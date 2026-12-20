import traceback
import sysdeps as sysd
import ftxtdeps as ftd
import logdeps as log

log.changeLogLevel(0)  # Set log level to DEBUG for devtools.py

def console():
    running = True
    sysver = sysd.sysver()
    startingLogLevel = log.getLogLevel()
    log.addEntry(0, "devtools", f"Developer console started. System version: {sysver}")
    print(f"{ftd.Style.RESET}{ftd.Style.BOLD}PythOS Developer Console {ftd.Style.NORMAL + ftd.Style.DIM}Version: {sysver}{ftd.Style.NORMAL}")

    while running:
        prompt = input("dev > ")
        log.addEntry(0, "devtools", f"User input received: {prompt}")
        if prompt == "error":
            log.addEntry(0, "devtools", "User initiated an error for testing purposes.")
            sysd.stopCode("75-73-65-72", "user_init", "User-initiated crash")
        elif prompt == "exit":
            log.setLogLevel(startingLogLevel)  # Restore the original log level
            log.addEntry(0, "devtools", "User exited the developer console.")

            running = False
        elif prompt == "exec":
            log.addEntry(0, "devtools", "User initiated code execution.")
            print(f"{ftd.Fore.YELLOW}Warning: You are about to execute arbitrary Python code. This can be dangerous and may compromise the security of your system. Proceed with caution. The PythOS Project takes no responsibillity for any data loss caused by this action.{ftd.Style.RESET}")
            try:
                toExec = input("dev exec > ")
                log.addEntry(0, "devtools", f"Executing user code: {toExec}")
                exec(toExec)
            except:
                log.addEntry(0, "devtools", "An error occurred while executing user code.")
                print()
                traceback.print_exc()
        elif prompt == "loglevel":
            log.addEntry(0, "devtools", "User initiated log level change.")
            print(f"Current log level: {log.getLogLevel()}")
            new_level = input("Enter new log level (0-4): ").strip()
            if new_level in ["0", "1", "2", "3", "4"]:
                log.setLogLevel(new_level)
                log.addEntry(1, "devtools", f"Log level changed to: {new_level}")
                print(f"Log level changed to: {new_level}")
                startingLogLevel = new_level  # Update the starting log level to the new level
            else:
                log.addEntry(3, "devtools", f"Invalid log level entered: {new_level}")
                print(f"{ftd.Fore.RED}Invalid log level. Please enter one of the following: 0, 1, 2, 3, 4{ftd.Style.RESET}")
        else:
            log.addEntry(0, "devtools", f"User entered invalid command: {prompt}")
            print(f"{ftd.Fore.RED}Error: Command '{prompt}' not found{ftd.Style.RESET}")

if __name__ == "__main__":
    console()
