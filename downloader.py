import yt_dlp
import sys
import os

os.environ["PATH"] += r";C:\ffmpeg\bin"

print("iniciando...")

def download(url, audio_only=False, quality="1080", output="./downloads"):
    
    os.makedirs(output, exist_ok=True)
    

    ydl_opts = {

        'outtmpl': f'{output}/%(title)s.%(ext)s',
        

        'format': 'bestaudio/best' if audio_only else f'bestvideo[height<={quality}]+bestaudio/best',
        

        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
        }] if audio_only else [],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    
    if len(sys.argv) < 2:
        print("Uso: python downloader.py <url> [--audio] [--quality 720]")
        sys.exit(1)
    
    url = sys.argv[1]
    audio_only = "--audio" in sys.argv
    
    quality = "1080"
    if "--quality" in sys.argv:
        idx = sys.argv.index("--quality")
        quality = sys.argv[idx + 1]
    
    download(url, audio_only, quality)