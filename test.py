import re

from ytmusicapi import YTMusic
from typing import Any, Optional

def _ytm() -> YTMusic:
    _client = YTMusic()
    return _client

def _upgrade_thumbnail(url: str) -> str:
    """Replace the size suffix on a YT thumbnail with a larger one."""

    if not url:
        return url
    return re.sub(r'=w\d+-h\d+.*$', '=w600-h600-l90-rj', url)

def _parse_duration(value: Any) -> int:
    if isinstance(value, int):
        return value
    if not isinstance(value, str):
        return 0
    parts = value.split(':')
    try:
        nums = [int(p) for p in parts]
    except ValueError:
        return 0
    if len(nums) == 2:
        return nums[0] * 60 + nums[1]
    if len(nums) == 3:
        return nums[0] * 3600 + nums[1] * 60 + nums[2]
    return 0

def _result_to_song(result: dict[str, Any]) -> Optional[dict[str, Any]]:
    video_id = result.get('videoId')
    if not video_id:
        return None
    artists = [
        a.get('name', '')
        for a in (result.get('artists') or [])
        if isinstance(a, dict) and a.get('name')
    ]
    thumbs = result.get('thumbnails') or []
    cover = thumbs[-1].get('url', '') if thumbs else ''
    cover = _upgrade_thumbnail(cover)
    album = result.get('album') or {}
    album_name = album.get('name', '') if isinstance(album, dict) else ''
    album_id = album.get('id', '') if isinstance(album, dict) else ''
    duration = result.get('duration_seconds') or _parse_duration(
        result.get('duration')
    )
    year_str = str(result.get('year') or '').strip()
    release_date = (
        year_str if len(year_str) == 4 and year_str.isdigit() else ''
    )
    return {
        'song_id': video_id,
        'name': result.get('title', ''),
        'artists': artists,
        'album_name': album_name,
        'album_id': album_id,
        'cover_url': cover,
        'duration': duration,
        'url': f'https://music.youtube.com/watch?v={video_id}',
        'explicit': bool(result.get('isExplicit')),
        'year': year_str,
        'release_date': release_date,
        'source': 'youtube',
    }

def get_album(browse_id: str) -> list[dict[str, Any]]:
    try:
        album = _ytm().get_album(browse_id) or {}
    except Exception:
        print('YouTube Music get_album failed for {}', browse_id)
        empty: tuple[list[dict[str, Any]], Optional[int]] = ([], None)
        return empty
    
    album_title = album['title']
    album_artist = album['artists'][0]['name']
    track_count = album['trackCount']
    year = album['year']
    track_duration = album['duration']

    tracks: list[dict[str, Any]] = []
    for song in album['tracks']:
        tracks.append({
            'song_id': song['videoId'],
            'name': song['title'],
            'artists': [
                a.get('name', '')
                for a in (song['artists'] or [])
                if isinstance(a, dict) and a.get('name')
            ],
            'album': song['album'],
            'duration': song.get('duration_seconds') or _parse_duration(song.get('duration')),
            'url': f'https://music.youtube.com/watch?v={song['videoId']}',
            'explicit': bool(song['isExplicit']),
            'track_number': song['trackNumber'],
        })

    thumbs = album.get('thumbnails') or []
    cover = thumbs[-1].get('url', '') if thumbs else ''
    cover = _upgrade_thumbnail(cover)

    return {
        'browse_id': browse_id,
        'name': album_title,
        'album_artist': album_artist,
        'cover_url': cover,
        'duration': track_duration,
        'url': f'https://music.youtube.com/browse/{browse_id}',
        'year': year,
        'source': 'youtube',
        'tracks': tracks,
        'track_count': track_count,
    }

# You'll Be Alright, Kid (Ch. 1) - MPREb_ah7gjzG3nDk
# You'll Be Alright, Kid - MPREb_hYjtgm0cnwt
# My Mess, My Heart, My Life. - MPREb_Z7xB0F5q25f

#  album = get_album('MPREb_erY8zYEE72T')
#  print(f'Album: {album['name']}')
#  print(f'-------------------------')
#  print(f'Artist: {album['album_artist']}')
#  print(f'Track Count: {album['track_count']}')
#  print(f'Year: {album['year']}')
#  print(f'Duration: {album['duration']}')
#  print(f'URL: {album['url']}')
#  print(f'-------------------------')
#  print(f'Tracks:')
#  for track in album['tracks']:
#      search_results = _ytm().search(f"{track['name']} {album['album_artist']}", filter="songs")
#      print(f'    - {track['track_number']} || {track['song_id']} || {track['name']} || {track['artists']} || {track['url']}')
#      print(f'      Search: {search_results[0]['videoId']} || {search_results[0]['title']} || {search_results[0]['album']['name']} || {search_results[0]['album']['name']}')



info = _ytm().get_song('d1yKrnPHAmo')
print(info)
