import shutil
from pathlib import Path

# 2

SRC = Path(__file__).parent / ".zshrc"
DEST = Path(__file__).home() / ".zshrc"

shutil.copy2(SRC, DEST)
