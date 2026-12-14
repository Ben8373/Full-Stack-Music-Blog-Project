import logging
import os
import requests

logger = logging.getLogger(__name__)

DISCOGS_SEARCH_URL = "https://api.discogs.com/database/search"


def fetch_discogs_cover_url(artist: str, album: str) -> str | None:
    """Return a cover image URL from Discogs for an artist/album pair, or None."""
    token = os.environ.get("DISCOGS_TOKEN", "").strip()
    user_agent = os.environ.get(
        "DISCOGS_USER_AGENT",
        "AnalogAlbumReviews/1.0 (+https://your-heroku-app-url.herokuapp.com)",
    ).strip()

    if not token:
        logger.warning("DISCOGS_TOKEN is not set; skipping Discogs cover lookup.")
        return None

    headers = {
        "User-Agent": user_agent,
        "Authorization": f"Discogs token={token}",
    }
    params = {
        "artist": artist,
        "release_title": album,
        "type": "release",
        "per_page": 1,
    }

    try:
        response = requests.get(
            DISCOGS_SEARCH_URL,
            headers=headers,
            params=params,
            timeout=8,
        )
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException as exc:
        logger.warning("Discogs request failed for %r - %r: %s", artist, album, exc)
        return None

    results = payload.get("results") or []
    if not results:
        return None

    cover_url = results[0].get("cover_image") or results[0].get("thumb")
    if not cover_url or "spacer.gif" in cover_url:
        return None

    return cover_url