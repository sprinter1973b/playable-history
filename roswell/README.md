# Playable History: Roswell, Georgia

A self-contained edition of the Woodstock Playable History game. It does not share the Woodstock story, photos, sponsor, analytics ID, or service-worker cache.

Open `index.html` over HTTP (`python3 -m http.server` from this folder). The game loads `stories/roswell.json`.

- `SOURCES.md` — sources for each stop
- `IMAGE-CREDITS.md` — photograph licenses
- `pitch.html` — a short description of this edition
- `node test.mjs` — checks every path, source id, and photo file

Rebuild the story after editing `tour_data.py` or `chapters.py`:

```
python3 build_story.py
```

The service worker uses cache name `ph-roswell-v1` and only deletes caches whose names start with `ph-roswell-`. Its scope is this folder.
