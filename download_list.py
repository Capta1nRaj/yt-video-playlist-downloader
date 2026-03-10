import yt_dlp
import sys
import os


def get_ffmpeg_path():
    """Find ffmpeg executable from PATH or common WinGet install locations."""
    import shutil

    path = shutil.which('ffmpeg')
    if path:
        return path

    winget_base = os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages")
    if os.path.exists(winget_base):
        for root, dirs, files in os.walk(winget_base):
            if "ffmpeg.exe" in files:
                return os.path.join(root, "ffmpeg.exe")

    return None


def get_js_runtimes():
    """Return available JS runtimes in yt-dlp format: runtime:path."""
    import shutil

    runtimes = []
    for runtime_name in ("node", "deno", "bun"):
        runtime_path = shutil.which(runtime_name)
        if runtime_path:
            runtimes.append(f"{runtime_name}:{runtime_path}")
    return runtimes

def download_from_file(file_path="links.txt", output_dir="downloads"):
    """Download videos from a list of URLs in a text file."""
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    print(f"Reading links from {file_path} and downloading to {output_dir}...")

    ffmpeg_path = get_ffmpeg_path()
    js_runtimes = get_js_runtimes()
    if not ffmpeg_path:
        print("⚠️  FFmpeg not found. Separate best video+audio streams cannot be merged, so quality may be limited.")
    if not js_runtimes:
        print("⚠️  No JavaScript runtime found (node/deno/bun). Some YouTube formats may be missing.")

    ydl_opts = {
        'format': 'bestvideo*+bestaudio/best',
        'merge_output_format': 'mp4',
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'noplaylist': True,
        'ffmpeg_location': ffmpeg_path,
        'js_runtimes': js_runtimes,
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
