# Fancy Text Library
# by @captainawsomejnr
# Original at captainawesomejnr/fancytextlib GitHub repo

import sys

class Fore:
    BLACK   = "\x1b[30m"
    RED     = "\x1b[31m"
    GREEN   = "\x1b[32m"
    YELLOW  = "\x1b[33m"
    BLUE    = "\x1b[34m"
    MAGENTA = "\x1b[35m"
    CYAN    = "\x1b[36m"
    WHITE   = "\x1b[37m"

class Back:
    BLACK   = "\x1b[40m"
    RED     = "\x1b[41m"
    GREEN   = "\x1b[42m"
    YELLOW  = "\x1b[43m"
    BLUE    = "\x1b[44m"
    MAGENTA = "\x1b[45m"
    CYAN    = "\x1b[46m"
    WHITE   = "\x1b[47m"

class Style:
    BOLD       = "\x1b[1m"
    DIM        = "\x1b[2m"     # The dim/faint code
    NORMAL     = "\x1b[22m"    # Turns off ONLY Bold and Dim (leaves colors alone)

    ITALIC     = "\x1b[3m"
    STRAIGHT   = "\x1b[23m"    # Turns off ONLY Italic (leaves colors alone)

    UNDERLINE  = "\x1b[4m"
    NOUNDER    = "\x1b[24m"    # Turns off ONLY Underline (leaves colors alone)

    BLINK      = "\x1b[5m"     # The blink code
    NOBLINK    = "\x1b[25m"    # Turns off ONLY Blink (leaves colors alone)

    INVERSE    = "\x1b[7m"     # Swaps foreground and background colors
    NOINVERSE  = "\x1b[27m"    # Turns off ONLY Inverse (leaves colors alone)

    HIDE       = "\x1b[8m"     # Hides text (useful for passwords)
    SHOW       = "\x1b[28m"    # Reveals hidden text (useful for most text)

    STRIKE     = "\x1b[9m"     # Turns off strikethrough
    UNSTRIKE   = "\x1b[29m"    # Turns off strikethrough
    
    RESET      = "\x1b[0m"     # Turns off EVERYTHING (colors + fonts)

class Cursor:
    UP       = "\x1b[1A"  # Moves cursor up one line
    DOWN     = "\x1b[1B"  # Moves cursor down one line
    RIGHT    = "\x1b[1C"  # Moves cursor right one column
    LEFT     = "\x1b[1D"  # Moves cursor left one column
    HOME     = "\x1b[H"   # Moves cursor to home position (top-left corner)
    END      = "\x1b[F"   # Moves cursor to end position (bottom-left corner)
class Screen:
    @staticmethod
    def CLEAR():
        print("\x1b[2J\x1b[H", end="") # Clears screen and moves cursor to home position
    @staticmethod
    def CLRSCRL():
        print("\x1b[3J", end="")
    @staticmethod
    def CLRLINE():
        print("\x1b[2K\r", end="")  # Clears the current line and returns cursor to start of line

class FancyStreamWrapper:
    # A proxy stream that intercepts standard prints to inject resets. 
    def __init__(self, wrapped_stream):
        self.wrapped_stream = wrapped_stream
        self.enabled = True  # Added enabled flag for pause/resume functions

    def write(self, text):
        # Bulletproof newline auto-reset logic.
        # This keeps multi-colored banners safe from mid-line resets!
        if self.enabled and text == "\n":
            self.wrapped_stream.write("\x1b[0m\n")
        else:
            self.wrapped_stream.write(text)

    def flush(self):
        """Required so functions like print() can clear the buffer."""
        self.wrapped_stream.flush()



# =======================================================
# INITIALISATION FOR WINDOWS (conhost.exe zero-dependency)
# =======================================================

# 1. Keep a permanent backup of the original terminal output stream
_ORIGINAL_STDOUT = sys.stdout

# 2. Force Windows to enable native Virtual Terminal (ANSI) support
if sys.platform == "win32":
    try:
        import ctypes
        from ctypes import wintypes

        # Set up constants for Windows Kernel console handles
        kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
        
        # CRITICAL FIX: Configure ctypes to handle 64-bit Windows pointers correctly
        kernel32.GetStdHandle.argtypes = [wintypes.DWORD]
        kernel32.GetStdHandle.restype = ctypes.c_void_p
        
        STD_OUTPUT_HANDLE = -11  # Equivalent to DWORD 4294967285 cast unsigned
        ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004

        # Get handle to current standard output console
        hOut = kernel32.GetStdHandle(STD_OUTPUT_HANDLE)
        
        # Check against typical 64-bit invalid handle values
        if hOut and hOut != ctypes.c_void_p(-1).value: 
            dwMode = wintypes.DWORD()
            # Fetch current console mode
            if kernel32.GetConsoleMode(ctypes.c_void_p(hOut), ctypes.byref(dwMode)):
                # Combine current flags with Virtual Terminal flag
                newMode = dwMode.value | ENABLE_VIRTUAL_TERMINAL_PROCESSING
                # Apply new mode directly to conhost.exe
                kernel32.SetConsoleMode(ctypes.c_void_p(hOut), newMode)
                
                # Send an anchor flush to register the console mode
                _ORIGINAL_STDOUT.write("\x1b[0m")
                _ORIGINAL_STDOUT.flush()
    except Exception:
        pass  # Fail gracefully if it runs in a headless environment

# 3. Hijack stdout with your custom proxy stream
sys.stdout = FancyStreamWrapper(_ORIGINAL_STDOUT)

class AutoReset:
    def autoResetPause():
        # Stop auto-resetting lines automatically.
        if isinstance(sys.stdout, FancyStreamWrapper):
            sys.stdout.enabled = False

    def autoResetResume():
        # Re-engage line-by-line auto-resetting and clear remaining styles.
        if isinstance(sys.stdout, FancyStreamWrapper):
            sys.stdout.enabled = True
        # Bypass print and push the reset sequence directly to the underlying terminal
        _ORIGINAL_STDOUT.write("\x1b[0m")
        _ORIGINAL_STDOUT.flush()
    
    PAUSE  = autoResetPause()
    RESUME = autoResetResume()