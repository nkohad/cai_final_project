"""Folders of the repository, found from the place of this file (src/paths.py).

A command-line script in scripts/<group>/ puts src/ on sys.path and then imports what it needs:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
    from paths import RESULTS
"""
import os

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
RESULTS = os.path.join(ROOT, "results")
