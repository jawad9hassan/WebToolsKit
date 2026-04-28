from yt_dlp import YoutubeDL


def download_url(url: str):
    with YoutubeDL() as ydl:
        ydl.download([url])