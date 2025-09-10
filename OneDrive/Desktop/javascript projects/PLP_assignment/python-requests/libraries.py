"""
Ubuntu-Inspired Image Fetcher
The Wisdom of Ubuntu: "I am because we are"

This program fetches images from the web while respecting community resources,
avoiding duplicates, and ensuring safe practices.
"""

import requests
import os
import hashlib
from urllib.parse import urlparse

# Directory where images will be saved
SAVE_DIR = "Fetched_Images"

def get_filename_from_url(url):
    """Extract a filename from a URL or generate one if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else "downloaded_image.jpg"

def get_file_hash(filepath):
    """Generate a hash for the given file to detect duplicates."""
    hasher = hashlib.md5()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hasher.update(chunk)
    return hasher.hexdigest()

def fetch_image(url):
    """Fetch an image from the given URL and save it if safe and unique."""
    try:
        # Fetch with headers for safety
        headers = {"User-Agent": "UbuntuImageFetcher/1.0"}
        response = requests.get(url, headers=headers, timeout=10, stream=True)
        response.raise_for_status()

        # Check important headers before saving
        content_type = response.headers.get("Content-Type", "")
        if "image" not in content_type:
            print(f"✗ Skipped (Not an image): {url}")
            return

        # Ensure directory exists
        os.makedirs(SAVE_DIR, exist_ok=True)

        # Get filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(SAVE_DIR, filename)

        # Save temporarily to check hash
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        # Check for duplicates
        new_file_hash = get_file_hash(filepath)
        for existing_file in os.listdir(SAVE_DIR):
            existing_path = os.path.join(SAVE_DIR, existing_file)
            if existing_path != filepath and get_file_hash(existing_path) == new_file_hash:
                os.remove(filepath)  # Remove duplicate
                print(f"✗ Duplicate skipped: {filename}")
                return

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("Connection strengthened. Community enriched.\n")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher 🌍")
    print("A tool for mindfully collecting images from the web\n")

    # Accept multiple URLs (space-separated)
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    for url in urls:
        fetch_image(url)

if __name__ == "__main__":
    main()