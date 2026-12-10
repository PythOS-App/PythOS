import platform

class ExitBehaviours:
    NORMQUIT   = 0
    SQUIT      = 1
    FORCEQUIT  = 2
    DEVCONSOLE = 10

keyboardInterruptBehaviour = ExitBehaviours.NORMQUIT

class SysKey:
    EXIT      = "⌘C" if platform.system() == "Darwin" else "^C"
    CONTINUE  = "Return" if platform.system() == "Darwin" else "Enter"
