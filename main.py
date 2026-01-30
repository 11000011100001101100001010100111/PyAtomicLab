# @://nsible/py_atomic_lab/bootloader [ENTRY VECTOR]
# -----------------------------------------------------------------------------
# PY ATOMIC LAB v13.2 (Alpha Distributable)
# -----------------------------------------------------------------------------
# Copyright (c) 2026 Æ§ Tech. All Rights Reserved.
#
# SYSTEM ARCHITECTURE:
#   - Core: Python 3.x Bootloader
#   - Shell: Termux / Linux Environment Compatible
#   - Theorem: 0t-strict (Zero-Trust Architecture/Verification)
#
# UPDATES (v13.2):
#   - INTEGRITY: Dependency verification (BS4/Requests).
#   - FILESYSTEM: Auto-detection of asset matrix.
#   - RECOVERY: Auto-trigger of DeepNet Harvester on first run.
# -----------------------------------------------------------------------------

#!/usr/bin/env python3
import sys
import os
import time
import subprocess
import importlib.util

# --- CONFIGURATION ---
REQUIRED_PKGS = ["requests", "bs4"]
REPO_DIR = "TERM_Repository"

# --- COLORS ---
C_RED = "\033[38;5;196m"
C_BRASS = "\033[38;5;220m"
C_GREEN = "\033[38;5;46m"
C_RESET = "\033[0m"

def print_banner():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"{C_RED}")
    print(r"      _____       ___   _                  _         _       _    ")
    print(r"     |  __ \     / _ \ | |                (_)       | |     | |   ")
    print(r"     | |__) |   / /_\ \| |_ ___  _ __ ___  _  ___   | | __ _| |__ ")
    print(r"     |  ___/    |  _  || __/ _ \| '_ ` _ \| |/ __|  | |/ _` | '_ \ ")
    print(r"     | |        | | | || || (_) | | | | | | | (__   | | (_| | |_) |")
    print(r"     |_|        \_| |_/ \__\___/|_| |_| |_|_|\___|  |_|\__,_|_.__/ ")
    print(f"{C_BRASS}           v13.2 ALPHA | DISTRIBUTABLE BUILD{C_RESET}")
    print("")

def check_dependencies():
    print(f"[*] Verifying Runtime Environment...")
    missing = []
    
    for pkg in REQUIRED_PKGS:
        spec = importlib.util.find_spec(pkg)
        if spec is None:
            # Handle bs4 naming quirk
            if pkg == "bs4":
                if importlib.util.find_spec("bs4") is None:
                    missing.append("beautifulsoup4")
            else:
                missing.append(pkg)
        print(f"    - {pkg}: {C_GREEN}OK{C_RESET}" if spec else f"    - {pkg}: {C_RED}MISSING{C_RESET}")

    if missing:
        print(f"\n{C_RED}[!] CRITICAL MISSING DEPENDENCIES: {', '.join(missing)}{C_RESET}")
        choice = input(f"{C_BRASS}[?] Attempt auto-install via pip? (y/n): {C_RESET}")
        if choice.lower() == 'y':
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install"] + missing)
                print(f"{C_GREEN}[+] Dependencies installed successfully.{C_RESET}")
                time.sleep(1)
            except:
                print(f"{C_RED}[!] Install failed. Please install manually.{C_RESET}")
                sys.exit(1)
        else:
            sys.exit(0)

def check_filesystem():
    print(f"[*] Verifying Asset Matrix...")
    if not os.path.exists(REPO_DIR):
        print(f"{C_BRASS}[!] Repository not found.{C_RESET}")
        print("    Initializing First-Run Harvest Protocol...")
        try:
            from pal_harvester import TERM_Harvester
            bot = TERM_Harvester()
            bot.run()
        except Exception as e:
            print(f"{C_RED}[!] First-run harvest failed: {e}{C_RESET}")
    else:
        count = len([name for name in os.listdir(REPO_DIR) if os.path.isdir(os.path.join(REPO_DIR, name))])
        print(f"    - TERM_Repository: {C_GREEN}FOUND ({count} elements){C_RESET}")
    
    time.sleep(0.5)

def launch_core():
    print(f"\n{C_GREEN}[*] All Systems Green. Launching Core...{C_RESET}")
    time.sleep(0.5)
    try:
        import curses
        from pal_core import TERM_TUI
        curses.wrapper(TERM_TUI)
    except ImportError:
        print(f"{C_RED}[!] 'curses' module not found. Are you on Windows? Use WSL or Linux.{C_RESET}")
    except Exception as e:
        # Curses error handling wrapper
        curses.endwin()
        print(f"{C_RED}[!] CRITICAL KERNEL PANIC: {e}{C_RESET}")

if __name__ == "__main__":
    print_banner()
    check_dependencies()
    check_filesystem()
    launch_core()

# @://nsible/end_transmission [0t-strict]
