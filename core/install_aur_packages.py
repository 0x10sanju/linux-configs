import subprocess
import sys
from pathlib import Path

CORE_PATH = Path(__file__).parent.parent
sys.path.insert(0, str(CORE_PATH))
from core.read_packages import read_packages

SCRIPT_DIR = Path(__file__).parent

if __name__ == "__main__":
    packages = read_packages(SCRIPT_DIR / "aur_packages.txt")
    print('[CORE] Installing packages listed in "aur_packages.txt"\n')
    subprocess.run(["paru", "-S", "--needed", *packages], check=True)
    print("[CORE] Installed packages / Core AUR packages already exist")
