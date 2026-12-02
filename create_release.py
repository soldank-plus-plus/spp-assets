"""Build the asset ZIP that can be extracted beside the Soldank++ binaries."""

from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile


def files_under(directory):
    return {
        path.relative_to(directory).as_posix(): path
        for path in directory.rglob("*")
        if path.is_file()
    }


def main():
    root = Path(__file__).resolve().parent
    upstream = root / "OpenSoldat"
    shared = upstream / "shared"

    entries = files_under(shared)
    entries["gostek.po"] = shared / "objects" / "gostek.po"
    entries["play-regular.ttf"] = upstream / "play-regular.ttf"
    for filename in ("weapons.ini", "weapons_realistic.ini"):
        entries[filename] = upstream / "server" / "configs" / filename

    entries.update(files_under(root / "Soldank++" / "runtime"))

    for filename in ("NOTICE.md", "Credits.md", "LICENSE.txt", "LICENSE-Play-OFL.txt"):
        entries[f"licenses/OpenSoldat/{filename}"] = upstream / filename

    output = root / "soldankpp-assets.zip"
    with TemporaryDirectory(dir=root) as temporary:
        archive_path = Path(temporary) / output.name
        with ZipFile(archive_path, "w", compression=ZIP_DEFLATED) as archive:
            for name, path in sorted(entries.items()):
                archive.write(path, name)
        archive_path.replace(output)
    print(output)


if __name__ == "__main__":
    main()
