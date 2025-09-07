import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_images(urls):
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    for url in urls:
        url = url.strip()
        if not url:
            continue

        try:
            # Fetch the image with precautions
            response = requests.get(url, timeout=10, stream=True)
            response.raise_for_status()

            # --- Precautions for unknown sources ---
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"✗ Skipped (not an image): {url}")
                continue

            # Extract filename from URL
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                filename = "downloaded_image.jpg"

            # --- Prevent duplicates using content hash ---
            file_bytes = response.content
            file_hash = hashlib.md5(file_bytes).hexdigest()
            filename = f"{file_hash}_{filename}"
            filepath = os.path.join(save_dir, filename)

            if os.path.exists(filepath):
                print(f"⚠ Skipped duplicate: {filename}")
                continue

            # Save the image safely
            with open(filepath, "wb") as f:
                f.write(file_bytes)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ Unexpected error for {url}: {e}")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    # Allow multiple URLs separated by commas
    urls = input("Please enter image URLs (separated by commas): ").split(",")
    fetch_images(urls)
