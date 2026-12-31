"""The command builds the typeface it is asked for."""

from pathlib import Path

import pytest
from fontTools.ttLib import TTFont

from fonts.cli import main


def test_builds_the_named_typeface(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    command = ["fonts", "--typeface", "rising-display", "--out", str(tmp_path), "build"]
    monkeypatch.setattr("sys.argv", command)
    with pytest.raises(SystemExit) as finished:
        main()

    assert finished.value.code == 0
    built = next(tmp_path.glob("*.ttf"))
    assert TTFont(built)["name"].getBestFamilyName() == "Rising Display"


def test_refuses_changes_to_a_typeface_without_a_recipe_to_turn(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    command = ["fonts", "--typeface", "rising-display", "--out", str(tmp_path), "build"]
    monkeypatch.setattr("sys.argv", [*command, "--change", "x_height=+4"])
    with pytest.raises(SystemExit) as finished:
        main()

    assert finished.value.code == 2
    assert not list(tmp_path.glob("*.ttf"))
