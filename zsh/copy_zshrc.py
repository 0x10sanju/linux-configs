import shutil
import time
from pathlib import Path

# 2

SRC = Path(__file__).parent / ".zshrc"
DEST = Path.home() / ".zshrc"


if __name__ == "__main__":
    if DEST.exists():
        backup_path = f".zshrc.bak-{int(time.time())}"
        print(f"[ZSH] Backup existing .zshrc to {backup_path}")
        shutil.copy2(DEST, Path.home() / backup_path)

    shutil.copy2(SRC, DEST)
    print("[ZSH] Copied .zshrc")
