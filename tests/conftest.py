from pathlib import Path

import pytest

from fonts.compiler import write_font
from fonts.rising_sans import rising_sans
from fonts.typeface import Typeface


@pytest.fixture(scope="session")
def typeface() -> Typeface:
    return rising_sans()


@pytest.fixture(scope="session")
def font_path(typeface: Typeface, tmp_path_factory: pytest.TempPathFactory) -> Path:
    return write_font(typeface, tmp_path_factory.mktemp("font"))
