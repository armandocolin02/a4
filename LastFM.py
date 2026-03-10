# lastfm.py

# Starter code for assignment 4 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Candido Armando Colin Mejia
# ccolinme@uci.edu
# 56964382

from WebAPI import WebAPI


class LastFM(WebAPI):

    def __init__(self, username = "rj"):
        super().__init__()
        self.username = username
        self.track_name = None
        self.artist = None
        self.album = None

    def load_data(self) -> None:

