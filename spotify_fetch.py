#!/usr/bin/env python3
"""Fetch Spotify playlist tracks using the internal API."""

import requests
import json
import re

PLAYLIST_ID = "2wadvxYoTuJp5fjcQNNEUf"

def get_playlist_tracks():
    """Try to fetch playlist data from Spotify's internal API."""

    # Try the internal API endpoint
    url = f"https://api.spotify.com/v1/playlists/{PLAYLIST_ID}"

    # First, we need to get an access token from the web player
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
    })

    # Try to get anonymous token from Spotify
    token_url = "https://open.spotify.com/get_access_token?reason=transport&productType=web_player"

    try:
        token_response = session.get(token_url)
        if token_response.status_code == 200:
            token_data = token_response.json()
            access_token = token_data.get('accessToken')

            if access_token:
                # Now fetch the playlist
                headers = {
                    'Authorization': f'Bearer {access_token}',
                    'Accept': 'application/json',
                }

                playlist_response = requests.get(url, headers=headers)

                if playlist_response.status_code == 200:
                    return playlist_response.json()
                else:
                    print(f"Playlist fetch failed: {playlist_response.status_code}")
                    print(playlist_response.text[:500])
        else:
            print(f"Token fetch failed: {token_response.status_code}")
    except Exception as e:
        print(f"Error: {e}")

    return None

def format_tracks_table(playlist_data):
    """Format tracks as a markdown table."""
    if not playlist_data:
        return "Could not fetch playlist data"

    tracks = playlist_data.get('tracks', {}).get('items', [])

    print(f"# {playlist_data.get('name', 'Unknown Playlist')}")
    print(f"\nTotal tracks: {len(tracks)}\n")
    print("| # | Track | Artist | Link |")
    print("|---|-------|--------|------|")

    for i, item in enumerate(tracks, 1):
        track = item.get('track', {})
        if track:
            name = track.get('name', 'Unknown')
            artists = ', '.join([a.get('name', '') for a in track.get('artists', [])])
            track_id = track.get('id', '')
            link = f"https://open.spotify.com/track/{track_id}" if track_id else ''
            print(f"| {i} | {name} | {artists} | [Link]({link}) |")

if __name__ == "__main__":
    data = get_playlist_tracks()
    if data:
        format_tracks_table(data)
    else:
        print("Failed to fetch playlist. The playlist may be private or Spotify blocked the request.")
