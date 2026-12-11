import sysdeps as sysd
import templates
import ftxtdeps as ftd

def console():
    running = True
    sysver = sysd.sysver()
    print(f"{ftd.Style.BOLD}PythOS Developer Console {ftd.Style.NORMAL + ftd.Style.DIM}Version: {sysver}{ftd.Style.NORMAL}")

    while running:
        prompt = input("dev > ")
        if prompt == "error":
            sysd.stopCode("75-73-65-72", "user_init", "User-initiated crash")
        elif prompt == "exit":
            running = False

if __name__ == "__main__":
    console()
