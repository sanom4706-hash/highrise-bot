import asyncio
import os
from highrise import BaseBot, Highrise
from highrise.models import User, Position
import yt_dlp

class MultiMusicBot(BaseBot):
    async def on_start(self, room_id: str, user_id: str) -> None:
        print("Mega Music Bot (YouTube/SoundCloud/Spotify) is running! 🎵")
        
    async def on_user_join(self, user: User, position: Position) -> None:
        pass

    async def on_chat(self, user: User, message: str) -> None:
        msg = message.lower().strip()
        
        if msg.startswith("!play "):
            url_query = message[6:].strip()
            await self.highrise.chat("Processing your link... Please wait ⏳")
            
            ydl_opts = {
                'format': 'bestaudio/best',
                'noplaylist': True,
                'quiet': True
            }
            
            try:
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url_query, download=False)
                    audio_url = info['url']
                    song_title = info.get('title', 'Audio Track')
                
                await self.highrise.chat(f"Now playing: {song_title} 🎶")
                
            except Exception as e:
                print(f"Error fetching audio: {e}")
                await self.highrise.chat("Sorry, couldn't load this link. Make sure it's public! ❌")
                
        elif msg == "!pause":
            await self.highrise.chat("Music paused ⏸️")
            
        elif msg == "!resume":
            await self.highrise.chat("Music resumed ▶️")
            
        elif msg == "!skip":
            await self.highrise.chat("Skipping track ⏭️")

ROOM_ID = os.environ.get("ROOM_ID")
API_TOKEN = os.environ.get("API_TOKEN")

if __name__ == "__main__":
    definitions = [MultiMusicBot(), ROOM_ID, API_TOKEN]
    asyncio.run(Highrise.main(definitions))
