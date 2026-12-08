import subprocess
from pathlib import Path

# 1

SCRIPT_DIR = Path(__file__).parent


def read_packages(path):
    packages = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            packages.append(line)

    return packages


if __name__ == "__main__":
    packages = read_packages(SCRIPT_DIR / "zsh_packages.txt")
    if packages:
        print("[ZSH] Installing zsh packages")
        subprocess.run(
            ["sudo", "pacman", "-S", "--needed", "--noconfirm", *packages], check=True
        )
        print("[ZSH] Installation complete / Packages already exist")
    else:
        print("[ZSH] No packages listed, nothing to do")
