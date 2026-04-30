#!/usr/bin/env python3
"""Convenience script to run the application from the project root."""

import sys
from pathlib import Path

# Add src directory to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

# Import and run the application
from ui.main_window import MainWindow


def main() -> None:
    """Run the desktop application."""
    app = MainWindow()
    app.run()


if __name__ == "__main__":
    main()
