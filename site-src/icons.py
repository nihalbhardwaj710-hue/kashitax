# Service icon tiles, the same artwork as the app. svc_tiles.json is written by the app repo's
# scripts/build-svc-icons.mjs from src/lib/svcLook.js (Phosphor Icons, MIT). Do not edit by hand.
import json, os
TILES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'svc_tiles.json')))

def svc_icon(slug, cat=None, variant='E'):
    t = TILES[slug]
    return f'<span class="ic ic{variant}" style="--c:{t["color"]}" aria-hidden="true">{t[variant]}</span>'
