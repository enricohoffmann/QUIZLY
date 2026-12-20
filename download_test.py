import yt_dlp

url = "https://www.youtube.com/watch?v=IPB5ioUna18"

options = {
    'format': 'bestaudio/best',
    "outtmpl": "audio_test/%(title)s.%(ext)s",
    "postprocessors": [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": "mp3",
        "preferredquality": "192",
    }],
}

with yt_dlp.YoutubeDL(options) as ydl:
    ydl.download([url])