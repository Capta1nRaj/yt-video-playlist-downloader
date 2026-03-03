import yt_dlp
import sys
import os

def fetch_links(url, output_file="links.txt"):
    """Fetch all video links from a YouTube playlist or channel."""
    print(f"Fetching links from: {url}...")
    
    # Options for yt-dlp to only extract IDs/URLs without downloading
    ydl_opts = {
        'extract_flat': True,  # Extract metadata only, don't download
        'quiet': True,
        'no_warnings': True,
        'force_generic_extractor': False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            result = ydl.extract_info(url, download=False)
            
            if 'entries' in result:
                # This handles playlists or channels (which act like playlists)
                video_data = []
                for entry in result['entries']:
                    if entry:
                        video_id = entry.get('id')
                        video_title = entry.get('title', 'Unknown Title')
                        if video_id:
                            url = f"https://www.youtube.com/watch?v={video_id}"
                            video_data.append(f"{video_title} | {url}")
                
                # Save to file
                with open(output_file, 'w', encoding='utf-8') as f:
                    for line in video_data:
                        f.write(line + '\n')
                
                print(f"Successfully fetched {len(video_data)} links.")
                print(f"Links saved with titles to: {os.path.abspath(output_file)}")
                return video_data
            else:
                # If it's just a single video
                video_title = result.get('title', 'Unknown Title')
                video_url = result.get('webpage_url')
                print(f"Single video detected: {video_title}")
                return [f"{video_title} | {video_url}"]

    except Exception as e:
        print(f"An error occurred: {e}")
        return []

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python fetch_links.py <youtube_url>")
        print("Example: python fetch_links.py https://www.youtube.com/playlist?list=...")
    else:
        url = sys.argv[1]
        fetch_links(url)