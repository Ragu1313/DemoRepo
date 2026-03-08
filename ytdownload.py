import yt_dlp

url = "https://youtu.be/erRpAM9lUxc?si=5zhBQf021jm2YNIp"

ydl_opts = {
    'format': 'bestvideo+bestaudio/best'
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])
