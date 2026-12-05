"""Image helpers for Steam game headers."""

from functools import lru_cache
import urllib.request
import urllib.error

from config import PLACEHOLDER_IMG, STEAM_IMG_URL


# AppID allowlist: Steam AppIDs are 6-digit numbers (100000-999999)
# This prevents SSRF by ensuring only valid Steam app IDs are used
_MIN_APPID = 100000
_MAX_APPID = 999999
_ALLOWED_CDN_DOMAINS = ("cdn.akamai.steamstatic.com", "steamcdn-a.akamaihd.net")


def _is_valid_appid(appid: int) -> bool:
    """Check if appid is within valid Steam range."""
    return _MIN_APPID <= appid <= _MAX_APPID


def _is_steam_cdn_url(url: str) -> bool:
    """Verify URL points to official Steam CDN domains."""
    return any(domain in url for domain in _ALLOWED_CDN_DOMAINS)


@lru_cache(maxsize=512)
def validate_image_url(url: str) -> bool:
    """Validate if an image URL is reachable (LRU cached).

    Only allows requests to official Steam CDN domains to prevent SSRF.
    """
    if not _is_steam_cdn_url(url):
        return False
    try:
        req = urllib.request.Request(url, method="HEAD",
                                    headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=2) as r:  # nosec B310
            return r.status == 200
    except Exception:
        return False


def get_game_image(appid) -> str:
    """Return Steam header image URL or a placeholder.

    Validates appid against allowlist (100000-999999) before constructing
    Steam CDN URL to prevent SSRF via CSV data injection.
    """
    try:
        appid_int = int(appid)
    except (TypeError, ValueError):
        return PLACEHOLDER_IMG

    if not _is_valid_appid(appid_int):
        return PLACEHOLDER_IMG

    url = STEAM_IMG_URL.format(appid=appid_int)

    # Double-check the constructed URL is a Steam CDN URL
    if not _is_steam_cdn_url(url):
        return PLACEHOLDER_IMG

    if validate_image_url(url):
        return url
    return PLACEHOLDER_IMG
