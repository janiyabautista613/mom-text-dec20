# SPDX-License-Identifier: MIT
"""Verify the entry is exactly one line of at most 120 characters."""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import ENTRY


def test_entry_shape() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, over the 120 limit"
    print(f"entry ok: {len(ENTRY)} chars, one line")


def test_program_output() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, os.path.join(here, "main.py")],
            check=True,
            env=env,
        )
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
            written = fh.read()
    assert written == ENTRY + "\n", f"unexpected entry.txt: {written!r}"
    print("entry.txt ok:", written.strip())


if __name__ == "__main__":
    test_entry_shape()
    test_program_output()
    print("all tests passed")
