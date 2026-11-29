"""Entry point for the frozen (PyInstaller) build: Windows .exe / Microsoft Store package."""
import sys

from super8.__main__ import main

if __name__ == "__main__":
    sys.exit(main())
