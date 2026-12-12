import traceback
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
        elif prompt == "exec":
            print(f"{ftd.Fore.YELLOW}Warning: You are about to execute arbitrary Python code. This can be dangerous and may compromise the security of your system. Proceed with caution. The PythOS Project takes no responsibillity for any data loss caused by this action.{ftd.Style.RESET}")
            try:
                exec(input("dev exec > "))
            except:
                print()
                traceback.print_exc()
        else:
            print(f"{ftd.Fore.RED}Error: Command '{prompt}' not found{ftd.Style.RESET}")

if __name__ == "__main__":
    console()
