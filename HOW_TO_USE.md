# 🚀 YouTube Bulk Downloader - Step-by-Step Guide

This guide shows you how to use the interactive **`start.py`** script to easily download entire playlists or channels in high quality.

---

## 🏗️ Quick Setup (First Time Only)
Run this command in your terminal to install prerequisites:
```powershell
pip install yt-dlp psutil
winget install Gyan.FFmpeg
```

---

## 🎬 How to Run
Instead of typing complex commands, simply run:
```powershell
python start.py
```

### 💬 What the Prompt Looks Like:
When you run `start.py`, it will ask you for a URL.

1.  **🔗 YouTube Link:** Paste the link to a Video, Playlist, or a Channel.
2.  **🔢 Parallel Downloads:** *Only for playlists/channels.* Enter how many videos you want to download at once (e.g., `10` or `20`). If you provide a single video link, this step is skipped automatically.

---

## 📊 Sample Results

### Example A: Fetching & Downloading a Playlist
**Command:** `python start.py`
**Input:** `https://www.youtube.com/playlist?list=PLgUwDviBIf0oF6QL8m22w1hIDC1vJ_BHz`

**Console Output:**
```text
========================================
   🚀 YOUTUBE BULK DOWNLOADER PRO   
========================================

🔗 Paste the YouTube Link: https://www.youtube.com/playlist?list=PLgUwDviBIf0oF6QL8m22w1hIDC1vJ_BHz

🔍 Step 1: Fetching video details from YouTube...
Successfully fetched 316 links.
Links saved with titles to: D:\yt-dl\links.txt

----------------------------------------
⚡ Step 2: Configure Download Speed
🔢 How many parallel downloads? (Suggested: 10-20): 20

🚀 Step 3: Starting high-quality downloads (20 threads)...
🔍 Auto-detected FFmpeg at: C:\Users\priya\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_8wekyb3d8bbwe\ffmpeg-8.0.1-full_build\bin\ffmpeg.exe
🛡️  Safety: Script will auto-stop if disk space drops below 1.0 GB.

Starting: https://www.youtube.com/watch?v=0bHoB32fuj0
Starting: https://www.youtube.com/watch?v=h3uDCJ5mvgw
Starting: https://www.youtube.com/watch?v=EAR7De6Goz4
...
✅ Session finished. Videos are in the 'downloads' folder.
```

---

### Example B: Fetching an Entire Channel
**Command:** `python start.py`
**Input:** `https://www.youtube.com/@takeUforward/videos`

**Console Output:**
```text
🔗 Paste the YouTube Link: https://www.youtube.com/@takeUforward/videos

🔍 Step 1: Fetching video details from YouTube...
Successfully fetched 503 links.
Links saved with titles to: D:\yt-dl\links.txt

⚡ Step 2: Configure Download Speed
🔢 How many parallel downloads? (Suggested: 10-20): 10

🚀 Step 3: Starting high-quality downloads (10 threads)...
...
DONE: Maximum Depth in Binary Tree | Height of Binary Tree | C++ | Java | https://www.youtube.com/watch?v=eD3tmO66aBA
DONE: Check for Balanced Binary Tree | C++ | Java | https://www.youtube.com/watch?v=Yt50Jfbd8Po
...
```

---

### Example C: Single Video Download (Auto-Detected)
**Command:** `python start.py`
**Input:** `https://youtu.be/URwVV5tTJIA`

**Console Output:**
```text
🔗 Paste the YouTube Link: https://youtu.be/URwVV5tTJIA

🔍 Step 1: Fetching video details from YouTube...
Single video detected: The new MacBook Air with M5
Links saved with titles to: D:\yt-dl\links.txt

🚀 Step 3: Starting high-quality download (1 thread)...
Starting: https://www.youtube.com/watch?v=URwVV5tTJIA
DONE: https://www.youtube.com/watch?v=URwVV5tTJIA
```
*Note: Step 2 is skipped automatically because only one video was found.*

---

## 📂 Where are the files?
1.  **`links.txt`**: A list of all video titles and their URLs for your records.
2.  **`downloads/`**: A folder containing all your high-quality MP4 videos.

---

### 💡 Pro Tip:
If your internet goes down or you close the window, just run `python start.py` again. Use the same URL, and the script will **automatically skip** the videos you've already finished!