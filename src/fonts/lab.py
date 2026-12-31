"""What fonts.rising.sh needs: the lab font, and the controls that turn it."""

import json
import shutil
from collections.abc import Sequence
from dataclasses import asdict
from pathlib import Path

from fonts.compiler import write_font
from fonts.rising_sans.recipe import Control
from fonts.typeface import Typeface


def write_lab(
    released: Typeface, lab: Typeface, controls: Sequence[Control], directory: Path, site: Path
) -> list[Path]:
    """Build both fonts in `directory`, then copy what the site serves to `site`."""
    site.mkdir(parents=True, exist_ok=True)
    built = [write_font(typeface, directory) for typeface in (released, lab)]
    files = [file for path in built for file in (path, path.with_suffix(".woff2"))]
    copied = [Path(shutil.copy(file, site)) for file in files]

    description = site / "controls.json"
    facts = {"version": released.version, "controls": [asdict(control) for control in controls]}
    description.write_text(json.dumps(facts, indent=2) + "\n")
    return [*copied, description]
