import yt_dlp
import vlc
import time

class YouTubeAudioClient:
    def __init__(self):
        self.player = vlc.MediaPlayer()

    def load(self, youtube_url: str):
        ydl_opts = {"format": "bestaudio/best", "quiet": True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(youtube_url, download=False)
            self.title = info.get("title", "Unknown")
            stream_url = info["url"]

        media = vlc.Media(stream_url)
        self.player.set_media(media)
        print(f"Loaded: {self.title}")

    def play(self):   self.player.play()
    def pause(self):  self.player.pause()
    def stop(self):   self.player.stop()

    def set_volume(self, vol: int):  # 0–100
        self.player.audio_set_volume(vol)

# Usage
client = YouTubeAudioClient()
client.load("https://www.youtube.com/watch?v=...")
client.play()
time.sleep(10)
client.pause()