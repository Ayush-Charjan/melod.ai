from flask import Flask, redirect, render_template, request, session, url_for, jsonify, render_template_string
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
import os

# Initialize Flask app
app = Flask(__name__)
load_dotenv()

# Load credentials from .env
CLIENT_ID = os.getenv('CLIENT_ID')
CLIENT_SECRET = os.getenv('CLIENT_SECRET')
REDIRECT_URI = os.getenv('REDIRECT_URI')
SCOPE = 'user-library-read playlist-read-private user-top-read user-read-private user-read-email'

# Session config
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'default-secret')
app.config['SESSION_COOKIE_NAME'] = 'spotify-session'

# Spotify Auth
sp_oauth = SpotifyOAuth(client_id=CLIENT_ID,
                        client_secret=CLIENT_SECRET,
                        redirect_uri=REDIRECT_URI,
                        scope=SCOPE,
                        show_dialog=True,
                        cache_path='.spotifycache')

# ---------------- ROUTES ---------------- #

@app.route('/')
def home():
    return '<h2>Welcome to Melod.ai</h2><a href="/login">Login with Spotify</a>'

@app.route('/login')
def login():
    auth_url = sp_oauth.get_authorize_url()
    return redirect(auth_url)

@app.route('/callback')
def callback():
    code = request.args.get('code')
    if code:
        token_info = sp_oauth.get_access_token(code)
        session['token_info'] = token_info
        return redirect(url_for('profile'))
    else:
        return "Authorization failed.", 400

@app.route('/profile')
def profile():
    token_info = get_token()
    if not token_info:
        return redirect(url_for('login'))
    sp = spotipy.Spotify(auth=token_info['access_token'])
    top_artists = sp.current_user_top_artists(limit=10)
    artists = [artist['name'] for artist in top_artists['items']]
    return f"Top 10 Artists: {', '.join(artists)}"

@app.route('/analyze')
def analyze():
    token_info = get_token()
    if not token_info:
        return redirect(url_for('login'))
    sp = spotipy.Spotify(auth=token_info['access_token'])
    try:
        track_info = get_top_tracks_no_audio_features(sp, limit=20)
        artist_ids = list(set([track['artist_id'] for track in track_info]))
        genre_data = get_genres(sp, artist_ids)
        artist_frequency = {}
        for track in track_info:
            artist_name = track['artist']
            artist_frequency[artist_name] = artist_frequency.get(artist_name, 0) + 1
        mood_analysis = {
            'avg_popularity': round(sum(t['popularity'] for t in track_info) / len(track_info), 2) if track_info else 0
        }
        return jsonify({
            'top_tracks': track_info,
            'genre_breakdown': genre_data,
            'artist_frequency': artist_frequency,
            'popularity_analysis': mood_analysis
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
@app.route('/visualize')
def visualize():
    token_info = get_token()
    if not token_info:
        return redirect(url_for('login'))

    sp = spotipy.Spotify(auth=token_info['access_token'])
    track_info = get_top_tracks_no_audio_features(sp, limit=20)
    artist_ids = list(set([track['artist_id'] for track in track_info]))
    genre_data = get_genres(sp, artist_ids)

    artist_frequency = {}
    for track in track_info:
        artist_name = track['artist']
        artist_frequency[artist_name] = artist_frequency.get(artist_name, 0) + 1

    mood_analysis = {
        'avg_popularity': round(sum(t['popularity'] for t in track_info) / len(track_info), 2) if track_info else 0
    }

    return render_template(
        'index2.html',
        genre_labels=list(genre_data.keys()),
        genre_values=list(genre_data.values()),
        artist_labels=list(artist_frequency.keys()),
        artist_values=list(artist_frequency.values()),
        mood=mood_analysis,
        tracks=track_info
    )

# ---------------- HELPER FUNCTIONS ---------------- #

def get_token():
    token_info = session.get('token_info', None)
    if not token_info:
        return None
    if sp_oauth.is_token_expired(token_info):
        try:
            token_info = sp_oauth.refresh_access_token(token_info['refresh_token'])
            session['token_info'] = token_info
        except Exception as e:
            print(f"Error refreshing token: {e}")
            return None
    return token_info

def get_top_tracks_no_audio_features(sp, limit=20):
    top_tracks = sp.current_user_top_tracks(limit=limit, time_range='medium_term')
    track_info = []
    for track in top_tracks['items']:
        track_info.append({
            'name': track['name'],
            'artist': track['artists'][0]['name'],
            'artist_id': track['artists'][0]['id'],
            'album': track['album']['name'],
            'popularity': track['popularity'],
            'explicit': track['explicit'],
            'duration_ms': track['duration_ms'],
            'track_uri': track['uri']
        })
    return track_info

def get_genres(sp, artist_ids):
    genres = {}
    for artist_id in artist_ids:
        try:
            artist = sp.artist(artist_id)
            for genre in artist['genres']:
                genres[genre] = genres.get(genre, 0) + 1
        except Exception as e:
            print(f"Error getting genres for {artist_id}: {e}")
            continue
    return genres
@app.route('/logout')
def logout():
    session.pop('token_info', None)
    return redirect(url_for('home'))    

if __name__ == '__main__':
    app.run(debug=True)
