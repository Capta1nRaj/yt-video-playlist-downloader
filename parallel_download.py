import yt_dlp
import sys
import os
import psutil
from concurrent.futures import ThreadPoolExecutor
import time

# --- CONFIGURATION ---
MIN_FREE_SPACE_GB = 1.0  # Stop if less than 1GB remains

def get_ffmpeg_path():
    """Tries to find ffmpeg in typical winget or local paths if not in PATH."""
    import shutil
    # Check if it's already in the path
    path = shutil.which('ffmpeg')
    if path:
        return path
    
    # Check common WinGet installation paths for Gyan.FFmpeg
    winget_base = os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages")
    if os.path.exists(winget_base):
        for root, dirs, files in os.walk(winget_base):
            if "ffmpeg.exe" in files:
                full_path = os.path.join(root, "ffmpeg.exe")
                print(f"🔍 Auto-detected FFmpeg at: {full_path}")
                return full_path
    
    return None # Let yt-dlp try its default as a last resort

FFMPEG_PATH = get_ffmpeg_path()
# ---------------------

def check_storage(directory="."):
    """Returns True if there is enough space, False otherwise."""
    obj_disk = psutil.disk_usage(os.path.abspath(directory))
    free_gb = obj_disk.free / (1024**3)
    if free_gb < MIN_FREE_SPACE_GB:
        print(f"\n⚠️  CRITICAL: Low Storage! Only {free_gb:.2f} GB left. (Minimum required: {MIN_FREE_SPACE_GB} GB)")
        return False
    return True

def download_video(link, output_dir):
    """Worker function to download a single video."""
    # Check storage BEFORE starting each download thread
    if not check_storage(output_dir):
        return "LOW_STORAGE"

    ydl_opts = {
        'format': 'bestvideo*+bestaudio/best',
        'merge_output_format': 'mp4',
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'noplaylist': True,
        'quiet': True,
        'no_warnings': False,
        'continuedl': True,
        'nooverwrites': True,
        'ffmpeg_location': FFMPEG_PATH, # <-- Explicitly tell it where ffmpeg is
    }
    
    try:
        url = link.split(" | ")[-1] if " | " in link else link
        print(f"Starting: {url}")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"DONE: {url}")
        return "SUCCESS"
    except Exception as e:
        print(f"FAILED: {link} -> {e}")
        return "FAILED"

def main(file_path="links.txt", max_workers=5):
    """Read links and download them in parallel with safety checks."""
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    output_dir = "downloads"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Initial storage check
    if not check_storage(output_dir):
        return

    with open(file_path, 'r', encoding='utf-8') as f:
        links = [line.strip() for line in f if line.strip()]

    print(f"🚀 Starting safe parallel download of {len(links)} videos with {max_workers} threads...")
    print(f"🛡️  Safety: Script will auto-stop if disk space drops below {MIN_FREE_SPACE_GB} GB.")
    if not FFMPEG_PATH:
        print("⚠️  FFmpeg not found. High resolutions that need stream merging may fall back to lower quality.")

    try:
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # We use a list to store futures so we can monitor them
            futures = [executor.submit(download_video, link, output_dir) for link in links]
            
            # Monitoring loop to check storage while threads are running
            for future in futures:
                # If storage gets full during execution, we should ideally stop submitting new ones
                if not check_storage(output_dir):
                    print("🛑 Stopping all future downloads due to low storage.")
                    executor.shutdown(wait=False, cancel_futures=True)
                    break
                
    except KeyboardInterrupt:
        print("\n🛑 Download cancelled by user.")
    
    print("\n✅ Session finished.")

if __name__ == "__main__":
    file_arg = sys.argv[1] if len(sys.argv) > 1 else "links.txt"
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    main(file_arg, workers)
