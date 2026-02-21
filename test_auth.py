#!/usr/bin/env python3

from ytmusicapi import YTMusic
import logging

logging.basicConfig(level=logging.DEBUG)

try:
    print("Testing YTMusic authentication...")
    ytmusic = YTMusic('browser.json')
    
    # Test basic connection
    print("Getting user info...")
    # Try a simple API call
    playlists = ytmusic.get_library_playlists(limit=1)
    print(f"✓ Authentication successful! Found {len(playlists) if playlists else 0} playlists")
    
    if playlists:
        print(f"First playlist: {playlists[0]['title']}")
    else:
        print("No playlists found - this might be normal if you have no playlists")

except Exception as e:
    print(f"✗ Authentication failed: {e}")
    print("\nTo fix this:")
    print("1. Go to https://music.youtube.com while logged in")
    print("2. Open Developer Tools (F12) → Network tab")
    print("3. Filter by 'browse' and find a POST request")
    print("4. Right-click → Copy → Copy request headers")
    print("5. Run: ytmusicapi browser")
    print("6. Paste the headers when prompted")