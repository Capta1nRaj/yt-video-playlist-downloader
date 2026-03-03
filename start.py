import subprocess
import os
import sys

def interactive_start():
    print("\n" + "="*40)
    print("   🚀 YOUTUBE BULK DOWNLOADER PRO   ")
    print("="*40 + "\n")
    
    # 1. Ask for the URL
    url = input("🔗 Paste the YouTube Link (Video, Playlist, or Channel): ").strip()
    if not url:
        print("❌ Error: You must provide a URL!")
        return

    # 2. Run the Fetcher
    print(f"\n🔍 Step 1: Fetching video details from YouTube...")
    try:
        # We run fetch_links.py as a subprocess
        result = subprocess.run(["python", "fetch_links.py", url], check=True)
    except Exception as e:
        print(f"❌ Error during fetching: {e}")
        return

    if not os.path.exists("links.txt") or os.path.getsize("links.txt") == 0:
        print("❌ Error: Could not find any videos at that link.")
        return

    # 3. Determine Number of Threads
    with open("links.txt", "r", encoding="utf-8") as f:
        link_count = sum(1 for line in f if line.strip())

    if link_count <= 1:
        threads = "1"
    else:
        print("\n" + "-"*40)
        print("⚡ Step 2: Configure Download Speed")
        threads = input("🔢 How many parallel downloads? (Suggested: 10-20): ").strip()
        if not threads:
            threads = "10"

    # 4. Run the Downloader
    print(f"\n🚀 Step 3: Starting high-quality download{'s' if link_count > 1 else ''} ({threads} thread{'s' if threads != '1' else ''})...")
    try:
        subprocess.run(["python", "parallel_download.py", "links.txt", threads], check=True)
    except KeyboardInterrupt:
        print("\n🛑 Downloads paused by user (Ctrl+C). Run again to resume!")
    except Exception as e:
        print(f"❌ Error during download: {e}")

    print("\n✨ Process Finished!")
    print("📂 Your videos are in the 'downloads' folder.")
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    interactive_start()
