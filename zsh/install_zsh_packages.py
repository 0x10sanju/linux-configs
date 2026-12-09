import subprocess
import sys
from pathlib import Path

CORE_PATH = Path(__file__).parent.parent
sys.path.insert(0, str(CORE_PATH))

from core.read_packages import read_packages

# 1

SCRIPT_DIR = Path(__file__).parent

if __name__ == "__main__":
    packages = read_packages(SCRIPT_DIR / "packages.txt")
    if packages:
        print("[ZSH] Installing zsh packages")
        subprocess.run(
            ["sudo", "pacman", "-S", "--needed", "--noconfirm", *packages], check=True
        )
        print("[ZSH] Installation complete / Packages already exist")
    else:
        print("[ZSH] No packages listed, nothing to do")
