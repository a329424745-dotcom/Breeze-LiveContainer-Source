#!/usr/bin/env python3
"""Build an AltStore/LiveContainer-compatible source for Breeze iOS."""
from __future__ import annotations

import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API_URL = "https://api.github.com/repos/breeze-project-org/Breeze/releases?per_page=100"
APP_VERSION_RE = re.compile(r"^v?(\d+(?:\.\d+){1,3})$")
IPA_RE = re.compile(r"^Breeze-iOS-v(.+)\.ipa$", re.IGNORECASE)

def fetch_releases():
    request = urllib.request.Request(
        API_URL,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "Breeze-LiveContainer-Source",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)

def version_key(value: str):
    match = APP_VERSION_RE.fullmatch(value)
    if not match:
        return None
    return tuple(int(part) for part in match.group(1).split("."))

def main():
    releases = fetch_releases()
    versions = []

    for release in releases:
        if release.get("draft") or release.get("prerelease"):
            continue

        tag = release.get("tag_name", "")
        tag_match = APP_VERSION_RE.fullmatch(tag)
        if not tag_match:
            continue
        version = tag_match.group(1)

        asset = next(
            (
                item for item in release.get("assets", [])
                if IPA_RE.fullmatch(item.get("name", ""))
                and IPA_RE.fullmatch(item.get("name", "")).group(1) == version
            ),
            None,
        )
        if not asset:
            continue

        download_url = asset.get("browser_download_url")
        if not download_url or not download_url.startswith("https://github.com/"):
            continue

        published = release.get("published_at") or release.get("created_at")
        if not published:
            published = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

        notes = (release.get("body") or "").strip()
        if not notes:
            notes = f"Breeze iOS {version}"

        versions.append({
            "version": version,
            "buildVersion": version,
            "date": published,
            "downloadURL": download_url,
            "size": int(asset.get("size", 0)),
            "minOSVersion": "15.0",
            "localizedDescription": notes,
        })

    # Semantic numeric ordering, independent of the API's release ordering.
    versions.sort(key=lambda item: version_key(item["version"]) or (), reverse=True)
    if not versions:
        raise RuntimeError(
            "No stable Breeze iOS IPA release was found; refusing to publish an empty source."
        )

    app = {
        "name": "Breeze",
        "bundleIdentifier": "com.zephyr.breeze",
        "developerName": "deretame",
        "subtitle": "使用 Flutter 开发的插件化漫画阅读器",
        "localizedDescription": (
            "Breeze 是一款跨平台漫画阅读器，漫画源以插件形式提供，"
            "支持本地阅读与云收藏。此软件源自动跟踪上游 GitHub 稳定版 iOS IPA。"
        ),
        "tintColor": "#E03030",
        "versions": versions,
    }

    source = {
        "name": "Breeze LiveContainer Source",
        "identifier": "a329424745-dotcom.Breeze-LiveContainer-Source",
        "apps": [app],
    }

    output = Path("apps.json")
    output.write_text(
        json.dumps(source, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {output}: {len(versions)} stable IPA version(s); latest={versions[0]['version']}")

if __name__ == "__main__":
    main()
