import time

class Text:
    def typewriter(text:str , duration: float, trailing: str = "\n"):
        for char in text:
            print(char, end = "")
            time.sleep(duration)
        print("", end = trailing)

class App:
    class Load:
        def fakeLoad(duration: float, name: str | None = None):
            if name == None:
                print("Loading...", end=" ")
            else:
                print(f"Loading {name}...", end=" ")
            for percent in range(0,100):
                print(f"{str(percent)}%")
                time.sleep(duration)
                todel = len(f"{str(percent)}%")
                for i in range(0,todel):
                    print("\x1b[P", end="")

        def loadingBar(total: int, width: int = 40, appName: str | None = None) -> None:
            # Hide cursor
            print("\x1b[?25l", end="", flush=True)
            
            try:
                for i in range(total + 1):
                    percent = i / total
                    filled = int(width * percent)
                    
                    # Build bar with ANSI green (\x1b[32m) and reset (\x1b[0m)
                    bar = f"\x1b[32m{'█' * filled}\x1b[0m{'-' * (width - filled)}"
                    
                    # \r moves cursor to start of line; \x1b[K clears from cursor to end of line
                    if appName:
                        print(f"\r\x1b[KLoading {appName}: [{bar}] {percent * 100:.0f}%", end="", flush=True)
                    else:
                        print(f"\r\x1b[KLoading: [{bar}] {percent * 100:.0f}%", end="", flush=True)

                    time.sleep(0.05)  # Simulate work
            finally:
                # Always restore cursor and move to a new line
                print("\x1b[?25h\n", end="", flush=True)                         

        
