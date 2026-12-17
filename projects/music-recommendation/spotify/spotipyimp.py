import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import pandas as pd

# Replace with your Spotify API credentials
client_id = 'e87a1c81281d45b8af2316c525499e72'
client_secret = '113827a94f9847719c25aab3f374c9f0'

# Authenticate with Spotify API
client_credentials_manager = SpotifyClientCredentials(client_id=client_id, client_secret=client_secret)
sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)

# Replace with your Spotify playlist ID
playlist_id = {2:'https://open.spotify.com/playlist/2qM28DGVJcI0CqQZzOUK7y?si=5e6088a67d044fcf ' #fearful
                ,1:'https://open.spotify.com/playlist/6U9QYnqBv7OnbPwxwZeHjc?si=553ae9030dd740ff'#disgusted
                ,5:'https://open.spotify.com/playlist/1QeUuinHXoc1aG7CCB1NOb?si=5f19a63d698347e6'#sad
                ,6:'https://open.spotify.com/playlist/0Uc7uMR6pTBL56mGhtBpvl?si=9bebf3124f974f0c'#surprised
                ,0:'https://open.spotify.com/playlist/3OM6EwcQdTl7Ca6GqAReS5?si=aa184cd03def473c'#angry
                ,4:'https://open.spotify.com/playlist/23XMxeXsMx2PYJhv0kxQx9?si=65b59c26a52d4199'#netuRAL
                ,3:'https://open.spotify.com/playlist/0bltczVZzL9YLDDOFAfEAn?si=78ec5120189749cc'#HAPPY 
}

# Fetch playlist tracks
results = sp.playlist_tracks(playlist_id)
tracks = results['items']
while results['next']:
    results = sp.next(results)
    tracks.extend(results['items'])

# Extract track information
track_list = []
for track in tracks:
    track_info = {
        'Name': track['track']['name'],
        'Album': track['track']['album']['name'],
        'Artists': ', '.join([artist['name'] for artist in track['track']['artists']]),
        'Release Date': track['track']['album']['release_date'],
        'Popularity': track['track']['popularity']
    }
    track_list.append(track_info)

# Create a DataFrame
df = pd.DataFrame(track_list)

# Export to CSV
csv_filename = 'spotify_playlist.csv'
df.to_csv(csv_filename, index=False)

print(f'Playlist "{playlist_id}" exported to "{csv_filename}" successfully.')
