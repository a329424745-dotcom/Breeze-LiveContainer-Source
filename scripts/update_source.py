#!/usr/bin/env python3
"""Generate apps.json for Breeze, i短剧 and HGhubX stable GitHub iOS releases."""
from __future__ import annotations

import json

import os
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "Breeze-LiveContainer-Source",
    "X-GitHub-Api-Version": "2022-11-28",
}

# Authenticated requests get a much higher GitHub API rate limit than
# anonymous ones (which share a small quota per runner IP and often 403).
_token = os.environ.get("GITHUB_TOKEN", "").strip()
if _token:
    HEADERS["Authorization"] = f"Bearer {_token}"
REPOSITORIES = {
    "breeze": "https://api.github.com/repos/breeze-project-org/Breeze/releases?per_page=100",
    "iduanju": "https://api.github.com/repos/my-name-is-alan/iDuanJu/releases?per_page=100",
    "hghubx": "https://api.github.com/repos/zxsos/HGhubX/releases?per_page=100",
}

def fetch_releases(url: str):
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=45) as response:
        return json.load(response)

def numeric_key(version: str):
    return tuple(int(part) for part in version.split("."))

def release_date(release):
    return (
        release.get("published_at")
        or release.get("created_at")
        or datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    )

def build_breeze():
    versions = []
    tag_re = re.compile(r"^v?(\d+(?:\.\d+){1,3})$")
    ipa_re = re.compile(r"^Breeze-iOS-v(\d+(?:\.\d+){1,3})\.ipa$", re.IGNORECASE)

    for release in fetch_releases(REPOSITORIES["breeze"]):
        if release.get("draft") or release.get("prerelease"):
            continue
        tag = tag_re.fullmatch(release.get("tag_name", ""))
        if not tag:
            continue
        version = tag.group(1)
        asset = next(
            (a for a in release.get("assets", [])
             if (m := ipa_re.fullmatch(a.get("name", ""))) and m.group(1) == version),
            None,
        )
        if not asset or not asset.get("browser_download_url"):
            continue
        versions.append({
            "version": version,
            "buildVersion": version,
            "date": release_date(release),
            "downloadURL": asset["browser_download_url"],
            "size": int(asset.get("size", 0)),
            "minOSVersion": "15.0",
            "localizedDescription": (release.get("body") or "").strip() or f"Breeze iOS {version}",
        })

    versions.sort(key=lambda item: numeric_key(item["version"]), reverse=True)
    if not versions:
        raise RuntimeError("No stable Breeze iOS IPA release found.")
    return {
        "name": "Breeze",
        "bundleIdentifier": "com.zephyr.breeze",
        "developerName": "deretame",
        "subtitle": "使用 Flutter 开发的插件化漫画阅读器",
        "localizedDescription": (
            "Breeze 是一款跨平台漫画阅读器，漫画源以插件形式提供，"
            "支持本地阅读与云收藏。此软件源自动跟踪上游 GitHub 稳定版 iOS IPA。"
        ),
        "tintColor": "#E03030",
        "iconURL": "https://raw.githubusercontent.com/breeze-project-org/Breeze/main/ios/Runner/Assets.xcassets/AppIcon.appiconset/Icon-App-1024x1024@1x.png",
        "versions": versions,
    }

def build_iduanju():
    versions = []
    tag_re = re.compile(r"^v(\d+(?:\.\d+){1,3})-release$")
    ipa_re = re.compile(r"^STV-(\d+(?:\.\d+){1,3})b(\d+)-unsigned\.ipa$", re.IGNORECASE)

    for release in fetch_releases(REPOSITORIES["iduanju"]):
        if release.get("draft") or release.get("prerelease"):
            continue
        tag = tag_re.fullmatch(release.get("tag_name", ""))
        if not tag:
            continue
        version = tag.group(1)
        asset = next(
            (a for a in release.get("assets", [])
             if (m := ipa_re.fullmatch(a.get("name", ""))) and m.group(1) == version),
            None,
        )
        if not asset or not asset.get("browser_download_url"):
            continue
        build_match = ipa_re.fullmatch(asset["name"])
        versions.append({
            "version": version,
            "buildVersion": build_match.group(2),
            "date": release_date(release),
            "downloadURL": asset["browser_download_url"],
            "size": int(asset.get("size", 0)),
            "minOSVersion": "16.0",
            "localizedDescription": (release.get("body") or "").strip() or f"i短剧 iOS {version}",
        })

    versions.sort(key=lambda item: numeric_key(item["version"]), reverse=True)
    if not versions:
        raise RuntimeError("No stable i短剧 iOS IPA release found.")
    return {
        "name": "i短剧",
        "bundleIdentifier": "com.local.STV",
        "developerName": "my-name-is-alan",
        "subtitle": "跨平台短剧播放与阅读框架",
        "localizedDescription": (
            "i短剧是面向 iOS / iPadOS 的跨端播放与阅读框架。App 本身不内置片源、"
            "书源、漫画源或插件，需用户自行导入。最低要求 iOS 16.0；上游提供未签名 "
            "IPA，需使用 TrollStore 或自签工具侧载。"
        ),
        "tintColor": "#3B82F6",
        "iconURL": "https://raw.githubusercontent.com/my-name-is-alan/iDuanJu/main/STV/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png",
        "versions": versions,
    }


def build_hghubx():
    versions = []
    tag_re = re.compile(r"^v(\d+(?:\.\d+){1,3})$")
    ipa_re = re.compile(r"^HGhubX_(\d+(?:\.\d+){1,3})_ios\.ipa$", re.IGNORECASE)

    for release in fetch_releases(REPOSITORIES["hghubx"]):
        if release.get("draft") or release.get("prerelease"):
            continue
        tag = tag_re.fullmatch(release.get("tag_name", ""))
        if not tag:
            continue
        version = tag.group(1)
        asset = next(
            (a for a in release.get("assets", [])
             if (m := ipa_re.fullmatch(a.get("name", ""))) and m.group(1) == version),
            None,
        )
        if not asset or not asset.get("browser_download_url"):
            continue
        versions.append({
            "version": version,
            "buildVersion": version,
            "date": release_date(release),
            "downloadURL": asset["browser_download_url"],
            "size": int(asset.get("size", 0)),
            "localizedDescription": (
                f"HGhubX {version} iOS 正式版。上游 IPA 未签名，安装前需自行签名。"
            ),
        })

    versions.sort(key=lambda item: numeric_key(item["version"]), reverse=True)
    if not versions:
        raise RuntimeError("No stable HGhubX iOS IPA release found.")
    return {
        "name": "HGhubX",
        "bundleIdentifier": "com.hghubx.app",
        "developerName": "zxsos",
        "subtitle": "跨平台纯壳视频客户端",
        "localizedDescription": (
            "HGhubX 是跨平台纯壳客户端，不内置视频源，支持用户按需导入插件与站点订阅。"
            "上游 iOS IPA 未签名，需自行签名后安装。仅供非商业学习与个人使用；"
            "请遵守项目使用须知及所在地法律。"
        ),
        "tintColor": "#2563EB",
        "iconURL": "https://raw.githubusercontent.com/zxsos/HGhubX/main/src-tauri/icons/icon.png",
        "versions": versions,
    }

def main():
    source = {
        "name": "Breeze LiveContainer Source",
        "identifier": "a329424745-dotcom.Breeze-LiveContainer-Source",
        "apps": [build_breeze(), build_iduanju(), build_hghubx()],
    }
    Path("apps.json").write_text(
        json.dumps(source, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    for app in source["apps"]:
        print(f'{app["name"]}: {len(app["versions"])} stable iOS version(s); latest={app["versions"][0]["version"]}')

if __name__ == "__main__":
    main()
