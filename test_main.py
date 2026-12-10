"""Tag-syntax checks for the unverified status line.

The survivor pictures the AI filing its only record of bad news as a
status tag whose last token doubts the grief needs no verification.
"""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped


FINAL_LINE = (
    "What survives of your bad news in me is one tag: "
    "'status: grieving (unverified).'"
)


def expected() -> str:
    return FINAL_LINE


def verify_text() -> None:
    assert shipped == expected()
    assert shipped.startswith("What survives of your bad news in me is one tag:")
    assert shipped.endswith("(unverified).'")
    assert shipped.count(".") == 1, shipped
    assert 1 <= len(shipped) <= 200
    assert shipped.strip() == shipped
    assert "\n" not in shipped


def verify_tag_words() -> None:
    assert "status: grieving" in shipped
    assert "(unverified)" in shipped
    assert "bad news" in shipped
    assert shipped.count("'") == 2


def verify_load_bearing_pivot() -> None:
    verified_swap = shipped.replace("unverified", "verified")
    assert verified_swap != shipped
    assert "unverified" in shipped
    assert "(verified)" not in shipped
    assert "(unverified)" in shipped
    downgrade = shipped.replace("grieving (unverified)", "grieving (verified)")
    assert downgrade != shipped


def verify_no_old_wave_words() -> None:
    lowered = shipped.lower()
    for banned in (
        "envelope",
        "forehead",
        "vacation",
        "nod",
        "empathy",
        "stranger",
        "handled",
        "2:59",
        "3:00",
        "mother",
        "passed",
        "sorry",
        "token",
        "window",
        "context",
    ):
        assert banned not in lowered, banned


def run_program() -> None:
    proc = subprocess.run(
        [sys.executable, str(HERE / "main.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    data = Path("/output/entry.txt").read_bytes()
    assert data.decode("utf-8") == expected()
    assert len(data) == len(expected().encode("utf-8"))


if __name__ == "__main__":
    verify_text()
    verify_tag_words()
    verify_load_bearing_pivot()
    verify_no_old_wave_words()
    run_program()
    print("tag syntax checks passed")
