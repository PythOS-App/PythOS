import platform
import signal
import sys
import time
import os
from ftxtdeps import *
import kbdhndlr as key
import logdeps as log

def sysver():
    scriptDir = os.path.dirname(os.path.abspath(__file__))
    sysverPath = os.path.join(scriptDir, "sysver.txt")
    with open(sysverPath, "r", encoding="utf-8") as file:
            return file.read()

# Deprecated, moved to kbdhndlr

if platform.system() == "Darwin":
    continueKey = "Return"
else:
    continueKey = "Enter"

if platform.system() == "Darwin":
    keyboardInterruptCombo = "⌘C"
else:
    keyboardInterruptCombo = "Ctrl-C"

class SysKey:
    END = keyboardInterruptCombo
    GO  = continueKey


def clear():
    # 'nt' means Windows, 'posix' covers Linux and macOS
    os.system('cls' if os.name == 'nt' else 'clear')

def gracefulShutdown(sig, frame):
    log.addEntry(1, "sysdeps", "Graceful shutdown initiated.")
    Screen.CLEAR()
    if key.keyboardInterruptBehaviour == key.ExitBehaviours.NORMQUIT:
        log.addEntry(1, "sysdeps", "Normal quit initiated by user.")
        sys.exit("PythOS has been quit.")
    elif key.keyboardInterruptBehaviour == key.ExitBehaviours.SQUIT:
        sys.exit("")
    elif key.keyboardInterruptBehaviour == key.ExitBehaviours.FORCEQUIT:
        sys.exit("PythOS has been quit.")
    else:
        stopCode("unknownInterruptBehaviour", "kbdhndlr", "The interrupt behaviour specified is unknown to the system. Perhaps you need to update?")

def stopCode(errorcode, origin, description):
    Screen.CLEAR()
    log.addEntry(4, origin, f"Critical error encountered. Origin: {origin}, Error Code: {errorcode}, Description: {description}")
    key.keyboardInterruptBehaviour = key.ExitBehaviours.NORMQUIT
    input(f"""{Fore.RED}ERROR!{Style.RESET}
PythOS ran into a critical error and can't recover.

     Origin: {origin}
 Error Code: {errorcode}
Description: {description}

Press {key.SysKey.CONTINUE} to quit the program.
{Style.DIM}Note: You can press {key.SysKey.EXIT} to quit PythOS, although your work will NOT be saved.""")

# Register the SIGINT signal (Ctrl+C) handler
signal.signal(signal.SIGINT, gracefulShutdown)
log.addEntry(0, "sysdeps", "Signal handler for SIGINT registered.")