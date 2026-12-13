"""Verify the shipped FPV Drone files and optionally write the installable ZIP."""
import argparse
import configparser
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "Data"
VERSION = "0.1.53"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check_files():
    expected = {}
    for line in (ROOT / "FILE_MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
        checksum, name = line.split("  ", 1)
        if name in expected:
            raise ValueError(f"Duplicate manifest entry {name}")
        expected[name] = checksum
    actual = {}
    for path in DATA.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink {path}")
        if path.is_file():
            actual[path.relative_to(DATA).as_posix()] = digest(path.read_bytes())
    if actual != expected:
        raise ValueError(f"Data differs from manifest: {actual.items() ^ expected.items()}")
    scripts = sorted((DATA / "Scripts").glob("*.pex"))
    if len(actual) != 46 or len(scripts) != 5:
        raise ValueError("Unexpected release file count")
    reader = ROOT / "Legacy/0.1.40/Tools/pex.js"
    subprocess.run(["node", reader, *scripts], check=True)
    return expected


def catalogue(name, encoding, prefix=""):
    strings = {}
    for line in (DATA / name).read_text(encoding=encoding).splitlines():
        if line.strip():
            key, text = line.split("\t", 1)
            key = key.removeprefix(prefix)
            if key in strings:
                raise ValueError(f"Duplicate translation {key}")
            strings[key] = text
    return strings


def check_menu():
    folder = DATA / "MCM/Config/FPVDrone"
    config = json.loads((folder / "config.json").read_text(encoding="utf-8"))
    defaults = configparser.ConfigParser(interpolation=None)
    defaults.read(folder / "settings.ini", encoding="utf-8")
    english = catalogue("Interface/FPVDrone/Localization/en.txt", "utf-8")
    translated = catalogue("Interface/Translations/FPVDrone_en.txt", "utf-16", "$FPV_")
    if not english["mcm.version"].startswith(VERSION + " "):
        raise ValueError("MCM version mismatch")
    for item in config["content"]:
        if item.get("valueOptions", {}).get("sourceType", "").startswith("ModSetting"):
            name, section = item["id"].split(":", 1)
            if not defaults.has_option(section, name):
                raise ValueError(f"Missing default for {name}")
        for key, field in (("fpvTextKey", "text"), ("fpvHelpKey", "help")):
            if key in item:
                label = item[key]
                if not english[label] == translated[label] == item[field]:
                    raise ValueError(f"MCM text mismatch for {label}")


def package(output, expected):
    output.mkdir(parents=True, exist_ok=False)
    archive = output / f"FPVDrone-{VERSION}.zip"
    with zipfile.ZipFile(archive, "x") as z:
        for name in sorted(expected):
            info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, (DATA / name).read_bytes(), zipfile.ZIP_DEFLATED, 9)
    with zipfile.ZipFile(archive) as z:
        if sorted(z.namelist()) != sorted(expected):
            raise ValueError("Archive contains unexpected entries")
        for name, checksum in expected.items():
            if digest(z.read(name)) != checksum:
                raise ValueError(f"Invalid ZIP entry {name}")
    line = f"{digest(archive.read_bytes())}  {archive.name}\n"
    (output / "SHA256SUMS").write_text(line, encoding="ascii", newline="\n")
    print(line.strip())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--check", action="store_true")
    action.add_argument("--output", type=Path)
    args = parser.parse_args()
    manifest = check_files()
    check_menu()
    print(f"Verified {len(manifest)} files and MCM settings for {VERSION}")
    if args.output:
        package(args.output, manifest)
