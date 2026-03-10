# lastfm.py

# Starter code for assignment 4 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Candido Armando Colin Mejia
# ccolinme@uci.edu
# 56964382

from WebAPI import WebAPI


class LastFM(WebAPI):

    def __init__(self, username ="rj"):
        super().__init__()
        self.username = username
        self.track_name = None
        self.artist = None
        self.album = None

    def load_data(self) -> None:
        url = f"http://ws.audioscrobbler.com/2.0/?method=user.getrecenttracks&user={self.username}&api_key={self.apikey}&format=json&limit=1"
        print(f"DEBUG: URL is {url}")
        music_data_dict = self._download_url(url)
        recent_tracks = music_data_dict.get('recenttracks', {})
        track_list = recent_tracks.get('track',[])

        if len(track_list) > 0:
            if isinstance(track_list, list):
                most_recent_track = track_list[0]
            else:
                most_recent_track = track_list

            self.track_name = most_recent_track.get('name')
            artist_info = most_recent_track.get('artist', {})
            self.artist = artist_info.get('#text')
            album_info = most_recent_track.get('album', {})
            self.album = album_info.get('#text')
    def transclude(self, message: str) -> str:
        if '@lastfm' in message and self.track is not None:
            updated_message = message.replace('@lastfm', str(self.track_name))
            return updated_message
        return message

