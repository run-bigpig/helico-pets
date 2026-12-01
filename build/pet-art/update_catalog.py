"""Merge a packaged pet's catalog entry without replacing newer versions."""

import argparse
import json
from pathlib import Path


def version_key(version):
    return tuple(map(int, version.split(".")))


def merge_catalog(catalog_path, entry_path):
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    packaged = json.loads(entry_path.read_text(encoding="utf-8"))
    if catalog["format"] != 1 or packaged["format"] != 1 or len(packaged["pets"]) != 1:
        raise ValueError("expected a Format 1 catalog and one packaged entry")

    entry = packaged["pets"][0]
    for index, current in enumerate(catalog["pets"]):
        if current["id"] != entry["id"]:
            continue
        if version_key(current["version"]) > version_key(entry["version"]):
            return
        if current["version"] == entry["version"]:
            if current["sha256"] != entry["sha256"]:
                raise ValueError("a published version cannot be replaced with a different ZIP")
            return
        catalog["pets"][index] = entry
        break
    else:
        catalog["pets"].append(entry)

    catalog_path.write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog", type=Path)
    parser.add_argument("entry", type=Path)
    args = parser.parse_args()
    merge_catalog(args.catalog, args.entry)
