# Melod.ai - Spotify Music Insights

Melod.ai is a web application that provides personalized music insights by analyzing your Spotify listening data. Discover your top tracks, favorite genres, artist preferences, and get visual representations of your music taste.

## Features

- **Spotify OAuth Integration**: Secure login with your Spotify account
- **Top Tracks Analysis**: View your most played tracks with popularity scores
- **Genre Breakdown**: Pie chart visualization of your music genres
- **Artist Frequency**: Bar chart showing your most listened artists
- **Popularity Analysis**: Average popularity score of your music taste
- **Interactive Dashboard**: Modern, responsive UI with tabbed navigation
- **Data Visualization**: Charts powered by Chart.js

## Technologies Used

- **Backend**: Python Flask
- **Frontend**: HTML, CSS (Tailwind CSS), JavaScript
- **Spotify API**: Spotipy library for API integration
- **Charts**: Chart.js for data visualization
- **Styling**: Tailwind CSS for responsive design

## Prerequisites

- Python 3.7+
- Spotify Developer Account (for API credentials)
- pip (Python package manager)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Ayush-Charjan/melod.ai.git
   cd melod.ai
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install flask spotipy python-dotenv
   ```

4. **Set up Spotify API credentials:**
   - Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
   - Create a new app
   - Copy your Client ID and Client Secret
   - Set the Redirect URI to `http://localhost:5000/callback`

5. **Create a `.env` file in the root directory:**
   ```
   CLIENT_ID=your_spotify_client_id
   CLIENT_SECRET=your_spotify_client_secret
   REDIRECT_URI=http://localhost:5000/callback
   FLASK_SECRET_KEY=your_random_secret_key
   ```

## Usage

1. **Run the application:**
   ```bash
   python app.py
   ```

2. **Open your browser and go to:**
   ```
   http://localhost:5000
   ```

3. **Login with Spotify:**
   - Click "Login with Spotify"
   - Authorize the application
   - Explore your music insights!

## API Endpoints

- `GET /` - Home page with login link
- `GET /login` - Initiate Spotify OAuth flow
- `GET /callback` - OAuth callback handler
- `GET /profile` - View top artists (basic)
- `GET /analyze` - JSON API for music analysis data
- `GET /visualize` - Visual dashboard with charts
- `GET /logout` - Logout and clear session

## Project Structure

```
melod.ai/
├── app.py                 # Main Flask application
├── index.html            # Full dashboard template
├── templates/
│   └── index2.html       # Simple visualization template
├── __pycache__/          # Python cache files
└── README.md            # This file
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Spotify for providing the Web API
- Spotipy library for Python Spotify API wrapper
- Chart.js for beautiful data visualizations
- Tailwind CSS for modern UI components

## Disclaimer

This application is not affiliated with Spotify AB. It uses Spotify's Web API for educational and personal use purposes.