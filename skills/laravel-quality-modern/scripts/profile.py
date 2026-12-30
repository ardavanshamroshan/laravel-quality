#!/usr/bin/env python3
"""Read selected local Composer metadata. Never boot the app or invoke Composer."""
import argparse
import json
import re
import sys
from pathlib import Path

TRACKED = (
    "laravel/framework", "laravel/boost", "illuminate/database", "illuminate/support",
    "livewire/livewire", "inertiajs/inertia-laravel", "filament/filament",
    "laravel/sanctum", "laravel/passport", "laravel/octane", "laravel/horizon",
    "pestphp/pest", "phpunit/phpunit", "laravel/pint", "larastan/larastan",
    "phpstan/phpstan", "rector/rector",
)


def read(root, path):
    if root not in path.resolve().parents:
        raise ValueError("external metadata path")
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return None


def versions(data, installed=False):
    if data is None:
        return None
    if isinstance(data, list) and installed:  # Composer 1
        packages = data
    else:
        packages = data["packages"] + data.get("packages-dev", [])
    return {p["name"]: p["version"] for p in packages if p["name"] in TRACKED}


def livewire_evidence(declared, locked, installed):
    name = "livewire/livewire"
    target = (locked or {}).get(name)
    local = (installed or {}).get(name)
    result = {"source": "unknown", "version": None, "major": None, "minor": None}

    if locked is not None and installed is not None and target != local:
        result["source"] = "mismatch"
    elif local or target:
        version = local or target
        result.update(source="installed" if local else "lock", version=version)
        release = re.fullmatch(r"v?([0-9]+)[.]([0-9]+)[.][0-9]+", version)
        if release:
            result.update(major=int(release[1]), minor=int(release[2]))
    elif name in declared:
        result["source"] = "constraint"
    elif installed is not None or locked is not None:
        result["source"] = "absent"

    return result


def profile(root):
    root = root.resolve()
    manifest = read(root, root / "composer.json")
    if manifest is None:
        raise ValueError("missing manifest")
    declared = {**manifest.get("require-dev", {}), **manifest.get("require", {})}
    config = manifest.get("config", {})
    vendor = (root / config.get("vendor-dir", "vendor")).resolve()
    if root not in vendor.parents:
        raise ValueError("external vendor path")
    locked = versions(read(root, root / "composer.lock"))
    installed = versions(read(root, vendor / "composer" / "installed.json"), installed=True)
    return {
        "php_constraint": declared.get("php"),
        "composer_platform_php": config.get("platform", {}).get("php"),
        "declared": {name: declared[name] for name in TRACKED if name in declared},
        "locked": locked,
        "installed_metadata": installed,
        "livewire": livewire_evidence(declared, locked, installed),
        "different_versions_in_both": sorted(
            name for name, version in (locked or {}).items()
            if name in (installed or {}) and installed[name] != version
        ),
        "layout_clues": [name for name in (
            "artisan", "bootstrap/app.php", "app/Http/Kernel.php", "routes/web.php",
            "routes/api.php", "app/Modules", "Modules", "app/Domain", "app/Livewire",
            "resources/views", "resources/js", "tests", "phpunit.xml", "phpstan.neon",
        ) if (root / name).exists()],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path("."))
    root = parser.parse_args().root.resolve()
    try:
        result = profile(root)
    except (OSError, ValueError, KeyError, AttributeError, TypeError):
        sys.exit("Check composer.json, local vendor path and Composer metadata. Inspect manually if unavailable.")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
