from flask import Flask, request, jsonify
import requests
import requests


app = Flask(_name_)

SPOTIFY_ACCESS_TOKEN = 'your_access_token'
SPOTIFY_DEVICE_ID = 'your_device_id'

@app.route('/play_song', methods=['PUT'])
def play_song():
    data = request.get_json()
    uri = data['uri']
    
    response = requests.put(
        f'https://api.spotify.com/v1/me/player/play?device_id={your_device_id}',
        json={'uris': [uri]},
        headers={
            'Authorization': f'Bearer {SPOTIFY_ACCESS_TOKEN}',
            'Content-Type': 'application/json'
        }
    )
    
    song_details = requests.get(
        f'https://api.spotify.com/v1/tracks/{uri.split(":")[-1]}',
        headers={
            'Authorization': f'Bearer {SPOTIFY_ACCESS_TOKEN}'
        }
    ).json()
    
    album_name = song_details['album']['name']
    singer_name = song_details['artists'][0]['name']
    
    return jsonify({
        'album': album_name,
        'singer': singer_name,
        'response': response.json()
    })

if _name_ == '_main_':
    app.run()



def play_song(emotion):
    song_info = misc_dist.get(emotion)
    if song_info:
        uri = song_info['uri']
        response = requests.put('http://your_backend_endpoint/play_song', json={'uri': uri})
        data = response.json()
        album_name = data['album']
        singer_name = data['singer']
        print(f'Playing "{album_name}" by {singer_name}')