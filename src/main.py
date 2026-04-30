"""Entry point for the application."""

from ui.main_window import MainWindow


def main() -> None:
    """Run the desktop application."""
    app = MainWindow()
    app.run()


if __name__ == "__main__":
    main()
