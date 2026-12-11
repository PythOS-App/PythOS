import sysdeps as sysd
import ftxtdeps as ftd

def console():
    running = True
    sysver = sysd.sysver()
    print(f"{ftd.Style.RESET}{ftd.Style.BOLD}PythOS Developer Console {ftd.Style.NORMAL + ftd.Style.DIM}Version: {sysver}{ftd.Style.NORMAL}")

    while running:
        prompt = input("dev > ")
        if prompt == "error":
            sysd.stopCode("75-73-65-72", "user_init", "User-initiated crash")
        elif prompt == "exit":
            running = False
        else:
            print(f"{ftd.Fore.RED}Error: Command '{prompt}' not found{ftd.Style.RESET}")

if __name__ == "__main__":
    console()
