# 📥 YT Video Downloader

A simple and fast YouTube video downloader built with Python. Download videos in multiple resolutions, extract audio, and manage your downloads with ease.

---

## ✨ Features

- Download YouTube videos in various resolutions (360p, 720p, 1080p, etc.)
- Extract audio as MP3
- Download entire playlists
- Progress bar during download
- Choose output directory
- Lightweight and easy to use via CLI

---

## 🛠️ Requirements

- Python 3.8+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) (or pytube)
- ffmpeg (for audio conversion)

---

## 🚀 Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/yt-video-downloader.git
cd yt-video-downloader

# Install dependencies
pip install -r requirements.txt
```

---

## 📦 Dependencies

```
yt-dlp
ffmpeg-python
tqdm
```

Install them manually:

```bash
pip install yt-dlp ffmpeg-python tqdm
```

> Also make sure `ffmpeg` is installed on your system:
> - **Windows**: [Download here](https://ffmpeg.org/download.html) and add to PATH
> - **Linux**: `sudo apt install ffmpeg`
> - **macOS**: `brew install ffmpeg`

---

## 💻 Usage

```bash
# Download a video (best quality by default)
python downloader.py https://www.youtube.com/watch?v=VIDEO_ID

# Download audio only (MP3)
python downloader.py https://www.youtube.com/watch?v=VIDEO_ID --audio

# Choose resolution
python downloader.py https://www.youtube.com/watch?v=VIDEO_ID --quality 720

# Set output folder
python downloader.py https://www.youtube.com/watch?v=VIDEO_ID --output ./videos

# Download a playlist
python downloader.py https://www.youtube.com/playlist?list=PLAYLIST_ID --playlist
```

---

## 📁 Project Structure

```
yt-video-downloader/
├── downloader.py       # Main script
├── requirements.txt    # Dependencies
├── README.md
└── downloads/          # Default output folder
```

---

## ⚠️ Disclaimer

This tool is intended for **personal use only**. Downloading copyrighted content without permission may violate YouTube's [Terms of Service](https://www.youtube.com/t/terms). Use responsibly.

---

## 📄 License

MIT License © 2025 — [Benjamin Montenegro](https://github.com/BenjaminMontenegro16)
