"""Install the included skills into an explicitly chosen skills directory."""

import argparse
import shutil
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", required=True, type=Path, help="Existing or new parent directory for skills")
    args = parser.parse_args()
    source = Path(__file__).resolve().parent / "skills"
    target = args.dest.expanduser().resolve()
    names = ("trazostudio-image-master", "trazostudio-image-review")
    if source == target or source in target.parents or target in source.parents:
        parser.error("Destination must be outside this package")
    for name in names:
        if (target / name).exists():
            parser.error(f"Destination already exists: {target / name}")
    target.mkdir(parents=True, exist_ok=True)
    for name in names:
        shutil.copytree(source / name, target / name)
        print(target / name)


if __name__ == "__main__":
    main()
