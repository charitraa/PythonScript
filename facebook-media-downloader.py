
import json
import os
import re
import hashlib
import mimetypes
import urllib.request
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed

INPUT_FILE = "media.json"
OUTPUT_DIR = "facebook_downloads"

os.makedirs(f"{OUTPUT_DIR}/images", exist_ok=True)
os.makedirs(f"{OUTPUT_DIR}/videos", exist_ok=True)


def safe_filename(url, index, content_type=""):
    parsed = urllib.parse.urlparse(url)
    name = os.path.basename(parsed.path)

    if not name or "." not in name:
        ext = mimetypes.guess_extension(
            content_type.split(";")[0].strip()
        ) if content_type else None
        name = f"media_{index}{ext or '.bin'}"

    name = re.sub(r'[<>:"/\\|?*]', "_", name)
    return f"{index:04d}_{name}"


def download(url, folder, index):
    try:
        if not url.startswith(("http://", "https://")):
            return f"SKIPPED: Unsupported URL: {url[:70]}"

        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0",
                "Referer": "https://www.facebook.com/"
            }
        )

        with urllib.request.urlopen(request, timeout=30) as response:
            content_type = response.headers.get("Content-Type", "")
            data = response.read()

        if not data:
            return f"FAILED: Empty file: {url[:70]}"

        filename = safe_filename(url, index, content_type)
        filepath = os.path.join(folder, filename)

        with open(filepath, "wb") as file:
            file.write(data)

        return f"DOWNLOADED: {filename} ({len(data) / 1024:.1f} KB)"

    except Exception as error:
        return f"FAILED: {url[:70]} | {error}"


def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        media = json.load(file)

    images = list(dict.fromkeys(media.get("images", [])))
    videos = list(dict.fromkeys(media.get("videos", [])))

    tasks = []

    for index, url in enumerate(images, 1):
        tasks.append((url, f"{OUTPUT_DIR}/images", index))

    for index, url in enumerate(videos, 1):
        tasks.append((url, f"{OUTPUT_DIR}/videos", index))

    print(f"Images found: {len(images)}")
    print(f"Videos found: {len(videos)}")
    print(f"Starting {len(tasks)} downloads...\n")

    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = [
            executor.submit(download, url, folder, index)
            for url, folder, index in tasks
        ]

        for future in as_completed(futures):
            print(future.result())

    print("\nDownload process finished.")
    print(f"Check the folder: {OUTPUT_DIR}/")


if __name__ == "__main__":
    main()
