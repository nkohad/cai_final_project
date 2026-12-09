"""Launcher: runs main() of src/qwen_right.py with the same command-line arguments."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from qwen_right import main  # noqa: E402

if __name__ == "__main__":
    main()
