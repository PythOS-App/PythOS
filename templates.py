import sysdeps as sysd
import ftxtdeps as ftd
import kbdhndlr as kbdh
import os
import logdeps as log

def enterToContinue(coloured=True):
    input(f"{ftd.Style.DIM if coloured else ""}Press {kbdh.SysKey.CONTINUE} to continue...{ftd.Style.RESET}")

def getFileDir(file=None):
    scriptDir = os.path.dirname(os.path.abspath(__file__))
    log.addEntry(0, "templates", f"Retrieving directory for file: {file if file else 'current script'}")
    if file is not None:
        log.addEntry(0, "templates", f"Full path for {file}: {os.path.join(scriptDir, file)}")
        return os.path.join(scriptDir, file)
    else:
        log.addEntry(0, "templates", f"Returning script directory: {scriptDir}")
        return scriptDir

