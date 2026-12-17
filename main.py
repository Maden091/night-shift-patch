#!/usr/bin/env python3
"""Entry point for the Night Shift Operator retro-futuristic mission patch."""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

ASSET_NAME = "entry.png"


def resolve_output_dir() -> Path | None:
    """Return the target output directory if configured or /output exists."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    default_output = Path("/output")
    if default_output.is_dir():
        return default_output
    return None


def validate_asset(entry_path: Path) -> bool:
    """Verify that entry.png exists as a non-empty regular file."""
    try:
        if not entry_path.is_file():
            print(f"Error: missing asset file: {entry_path}", file=sys.stderr)
            return False
        if entry_path.stat().st_size <= 0:
            print(f"Error: asset file is empty: {entry_path}", file=sys.stderr)
            return False
    except OSError as exc:
        print(f"Error: cannot inspect asset file {entry_path}: {exc}", file=sys.stderr)
        return False
    return True


def main() -> int:
    entry_path = Path(__file__).resolve().parent / ASSET_NAME
    if not validate_asset(entry_path):
        return 1

    output_dir = resolve_output_dir()

    if output_dir is not None:
        try:
            output_dir.mkdir(parents=True, exist_ok=True)
            target_path = output_dir / ASSET_NAME
            if target_path.resolve() != entry_path:
                shutil.copy2(entry_path, target_path)
        except OSError as exc:
            print(
                f"Warning: could not copy {ASSET_NAME} to {output_dir}: {exc}",
                file=sys.stderr,
            )

    print(ASSET_NAME)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
