#!/usr/bin/env python3
"""Update the cask from the latest stable GitHub release. Standard library only."""
import hashlib
import json
import re
import urllib.request
from pathlib import Path

REPO = "EckPhi/billcraft"
ASSET = "BillCraft-macOS-arm64.dmg"
VERSION = re.compile(r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
DIGEST = re.compile(r"sha256:([a-f0-9]{64})")


def release_details(release):
    version = VERSION.fullmatch(release["tag_name"])
    if not version or release.get("draft") or release.get("prerelease"):
        raise ValueError("Expected a stable version tag")
    assets = [asset for asset in release["assets"] if asset["name"] == ASSET]
    if len(assets) != 1 or assets[0]["state"] != "uploaded":
        raise ValueError("Expected exactly one uploaded macOS DMG")
    digest = DIGEST.fullmatch(assets[0].get("digest") or "")
    if not digest:
        raise ValueError("Missing or invalid release asset digest")
    tag = release["tag_name"]
    return tag[1:], digest[1], f"https://github.com/{REPO}/releases/download/{tag}/{ASSET}"


def update_cask(source, version, digest):
    old_version = re.search(r'^  version "([0-9]+\.[0-9]+\.[0-9]+)"$', source, re.M)
    old_digest = re.search(r'^  sha256 "([a-f0-9]{64})"$', source, re.M)
    if not old_version or not old_digest:
        raise ValueError("Unexpected cask format")
    if version == old_version[1]:
        if digest != old_digest[1]:
            raise ValueError("Existing version asset changed; review manually")
        return source
    if tuple(map(int, version.split("."))) < tuple(map(int, old_version[1].split("."))):
        raise ValueError("Refusing to downgrade the cask")
    source = source.replace(old_version[0], f'  version "{version}"', 1)
    return source.replace(old_digest[0], f'  sha256 "{digest}"', 1)


def main():
    cask = Path(__file__).resolve().parents[1] / "Casks/billcraft.rb"
    with urllib.request.urlopen(f"https://api.github.com/repos/{REPO}/releases/latest", timeout=60) as response:
        release = json.load(response)
    version, digest, url = release_details(release)
    source = cask.read_text()
    updated = update_cask(source, version, digest)
    if updated == source:
        print(f"Already at {version}")
        return
    hasher = hashlib.sha256()
    with urllib.request.urlopen(url, timeout=120) as response:
        for chunk in iter(lambda: response.read(1024 * 1024), b""):
            hasher.update(chunk)
    if hasher.hexdigest() != digest:
        raise ValueError("Downloaded DMG does not match GitHub's published digest")
    cask.write_text(updated)
    print(f"Updated cask to {version}")


if __name__ == "__main__":
    main()
