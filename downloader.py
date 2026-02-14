import yt_dlp

def download_youtube_audio(youtube_url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': '%(title)s.%(ext)s',
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print("Inizio download...")
        ydl.download([youtube_url])
        print("Download e conversione completati!")

video_url = input("Inserisci l'URL del video YouTube: ")
download_youtube_audio(video_url)