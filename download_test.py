import yt_dlp

url = "https://www.youtube.com/watch?v=isA1--m7Avk"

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