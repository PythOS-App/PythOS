import platform

class ExitBehaviours:
    NORMQUIT   = "normalQuit"
    SQUIT      = "suppressedQuit"
    DEVCONSOLE = "console"

keyboardInterruptBehaviour = ExitBehaviours.NORMQUIT

class SysKey:
    EXIT      = "⌘C" if platform.system() == "Darwin" else "^C"
    CONTINUE  = "Return" if platform.system() == "Darwin" else "Enter"
