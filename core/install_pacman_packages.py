import subprocess
import sys
from pathlib import Path

CORE_PATH = Path(__file__).parent.parent
sys.path.insert(0, str(CORE_PATH))
from core.read_packages import read_packages

SCRIPT_DIR = Path(__file__).parent

if __name__ == "__main__":
    packages = read_packages(SCRIPT_DIR / "pacman_packages.txt")
    print('[CORE] Installing packages listed in "pacman_packages.txt"\n')
    subprocess.run(
        ["sudo", "pacman", "-S", "--needed", "--noconfirm", *packages], check=True
    )
    print("[CORE] Installed core packages / Core packages already exist")
