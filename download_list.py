import yt_dlp
import sys
import os

def download_from_file(file_path="links.txt", output_dir="downloads"):
    """Download videos from a list of URLs in a text file."""
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    print(f"Reading links from {file_path} and downloading to {output_dir}...")

    ydl_opts = {
        'format': 'best[ext=mp4]/best', # Get best single file (usually 720p mp4) to avoid merging
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'noplaylist': True,
    }

    with open(file_path, 'r', encoding='utf-8') as f:
        links = []
        for line in f:
            line = line.strip()
            if not line:
                continue
            # If the line has 'Title | URL', extract only the URL
            if " | " in line:
                links.append(line.split(" | ")[-1])
            else:
                links.append(line)

    print(f"Starting download of {len(links)} videos...")

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download(links)
        print("Download complete.")
    except Exception as e:
        print(f"An error occurred during download: {e}")

if __name__ == "__main__":
    file_arg = sys.argv[1] if len(sys.argv) > 1 else "links.txt"
    download_from_file(file_arg)
