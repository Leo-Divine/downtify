import yt_dlp_ejs
url = f'https://music.youtube.com/watch?v={'fdEyPrw0Z2I'}'
print(yt_dlp_ejs)
with yt_dlp_ejs.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])


