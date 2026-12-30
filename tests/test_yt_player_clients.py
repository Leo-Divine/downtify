"""The default YouTube player clients handed to yt-dlp."""

from yt_dlp.extractor.youtube._base import INNERTUBE_CLIENTS

from downtify.downloader import (
    _DEFAULT_YT_PLAYER_CLIENTS,
    _yt_player_clients,
)


def test_every_default_client_is_known_to_ytdlp():
    # yt-dlp skips clients it doesn't know, so a misspelt or retired one
    # would otherwise go unnoticed.
    unknown = [
        c for c in _DEFAULT_YT_PLAYER_CLIENTS if c not in INNERTUBE_CLIENTS
    ]
    assert unknown == []


def test_env_override_still_wins(monkeypatch):
    monkeypatch.setenv('DOWNTIFY_YT_PLAYER_CLIENTS', 'web, mweb')
    assert _yt_player_clients() == ['web', 'mweb']


def test_default_used_without_override(monkeypatch):
    monkeypatch.delenv('DOWNTIFY_YT_PLAYER_CLIENTS', raising=False)
    assert _yt_player_clients() == list(_DEFAULT_YT_PLAYER_CLIENTS)
