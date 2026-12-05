"""Stable kit URLs.

Consumers used to hard-code the cache-busting version of a kit in their own
templates: ``/flat/dark/theme.css?v=9`` appeared in 14 files across 11 repos, so a
kit change meant editing all of them and deploying every site. The version now
lives here, and a template links ``/kit/flat/dark`` for good.
"""

from __future__ import annotations

from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse

from apps.config import CDN_ROOT

router = APIRouter(tags=["kits"])

# Bump when a kit's CSS changes: every consumer picks it up on the next request
# instead of waiting for a year-long immutable cache to expire.
KIT_VERSION = 10

_KITS = ("flat", "material", "brutalism", "glassmorphism", "neomorphism")
_MODES = ("dark", "light")


@router.get("/kit/{language}")
def kit_default(language: str) -> RedirectResponse:
    """A kit with no theme named: serve its dark theme."""
    return _redirect(language, "dark")


@router.get("/kit/{language}/{mode}")
def kit(language: str, mode: str) -> RedirectResponse:
    """302 to the current theme.css, so the caller never learns the version."""
    return _redirect(language, mode)


def _redirect(language: str, mode: str) -> RedirectResponse:
    if language in _KITS:
        if mode not in _MODES:
            raise HTTPException(status_code=404, detail="unknown theme")
        target = f"/{language}/{mode}/theme.css?v={KIT_VERSION}"
    elif language.startswith("custom-") and (CDN_ROOT / language / "theme.css").is_file():
        target = f"/{language}/theme.css?v={KIT_VERSION}"
    else:
        raise HTTPException(status_code=404, detail="unknown kit")
    # The cache policy belongs to CacheControlMiddleware, in one place.
    return RedirectResponse(target, status_code=302)
