"""Basic project-structure checks that do not require Discord credentials."""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_bot_entry_point_exists() -> None:
    assert (PROJECT_ROOT / "bot" / "main.py").is_file()


def test_environment_template_exists() -> None:
    assert (PROJECT_ROOT / "bot" / ".env.example").is_file()
