from pathlib import Path


def read_packages(path: Path):
    packages = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            packages.append(line)

    return packages
