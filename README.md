# 🚀 YouTube Bulk Downloader (High Quality & Fast)

A powerful set of Python scripts to fetch all video links from a YouTube channel/playlist and download them in the **highest available quality** (1080p, 1440p, 4K) using parallel threads.

---

## 🛠 Features

*   **Bulk Link Fetcher:** Extracts all video titles and URLs from any channel or playlist.
*   **Parallel Downloads:** Download up to 20+ videos at once (customizable).
*   **High-Quality Output:** Automatically merges best video + best audio using FFmpeg.
*   **Smart Safety:** Auto-stops if disk space drops below 1.0 GB.
*   **Auto-Detection:** Automatically finds FFmpeg even if not in your Windows PATH.
*   **Resume-able:** Picks up exactly where it left off if interrupted.

---

## 🏗 Installation (Windows)

The easiest way is to use the included `setup_windows.bat` file:

1.  **Run Setup:** Double-click `setup_windows.bat`. (It will install `yt-dlp`, `psutil`, and `FFmpeg` for you).
2.  **Restart Terminal:** Close and reopen your terminal/PowerShell window.

### 📝 Manual Install:
If you prefer doing it yourself, run:
```powershell
pip install -r requirements.txt
winget install Gyan.FFmpeg
```

---

## 🚀 How to Use

The easiest way is to use the interactive starter script:

```powershell
python start.py
```

### 💬 What it does:
1.  **🔗 Prompts for URL:** Enter the link to a video, playlist, or channel.
2.  **🔍 Fetches Details:** Automatically extracts titles and URLs and saves them to `links.txt`.
3.  **🔢 Auto-configures Speed:** 
    *   If it's a **single video**, it starts downloading immediately.
    *   If it's a **playlist**, it asks you for the number of parallel downloads (e.g., 20) and then starts.
4.  **📺 Downloads in High Quality:** Automatically finds FFmpeg and merges video + audio into a high-quality MP4.

---

### 🐢 Advanced/Manual Usage
If you prefer running individual pieces of the engine:

**1. Fetch Links Only:**
```powershell
python fetch_links.py <URL>
```

**2. Download from List:**
```powershell
python parallel_download.py links.txt <threads>
```

---

## ⚙️ Configuration
You can open `parallel_download.py` to change these settings:
- `MIN_FREE_SPACE_GB`: Safety margin for disk space (default: 1.0GB).
- `max_workers`: Number of simultaneous downloads (default: 5).

---

## 📂 Project Structure
*   `fetch_links.py`: 🔗 Scraper for video titles and URLs.
*   `parallel_download.py`: ⚡ High-speed, high-quality downloader.
*   `setup_windows.bat`: 🛠 Auto-installer for Windows.
*   `requirements.txt`: 📦 Python library dependencies.
*   `links.txt`: 📃 Generated list of videos and URLs.

---

## 🛡️ Safety Note
Do not download more than **30 videos at once** to avoid being rate-limited by YouTube or slowing down your computer's internet and disk speed.

---

## 🔗 GitHub Repository
You can find the source code and updates at:
[https://github.com/Capta1nRaj/yt-video-playlist-downloader](https://github.com/Capta1nRaj/yt-video-playlist-downloader)

---

### 📺 Happy Learning!
*Created for taking your technical courses offline.*