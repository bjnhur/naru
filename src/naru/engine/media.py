"""Assets owned by the opt-in YouTube card renderer."""

import hashlib
import json
from importlib.resources import files

from . import config as engine_config
from .routes import claim_output

MANIFEST = ".naru-youtube-assets.json"
RESOURCE_NAMES = ("youtube.js", "youtube.css")


def clean_youtube_assets():
    manifest = engine_config.OUT_DIR / MANIFEST
    try:
        record = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return
    if not isinstance(record, dict) or record.get("owner") != "naru-youtube-v1":
        return
    hashes = record.get("files")
    if not isinstance(hashes, dict):
        return
    for name in RESOURCE_NAMES:
        relative = f"assets/naru-{name}"
        path = engine_config.OUT_DIR / relative
        if path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == hashes.get(relative):
            path.unlink()
    manifest.unlink()


def build_youtube_assets(items):
    if not any(item.get("has_youtube_thumbnail", False) for item in items):
        return {}
    resources, hashes = {}, {}
    for name in RESOURCE_NAMES:
        data = files("naru").joinpath("defaults", name).read_bytes()
        relative = f"assets/naru-{name}"
        destination = engine_config.OUT_DIR / relative
        claim_output(destination, f"YouTube resource {name}")
        destination.write_bytes(data)
        digest = hashlib.sha256(data).hexdigest()
        hashes[relative] = digest
        resources[name] = f"{engine_config.BASE_URL}/{relative}?v={digest[:12]}"
    manifest = engine_config.OUT_DIR / MANIFEST
    claim_output(manifest, "YouTube asset manifest")
    manifest.write_text(json.dumps({"owner": "naru-youtube-v1", "files": hashes}), encoding="utf-8")
    return resources
