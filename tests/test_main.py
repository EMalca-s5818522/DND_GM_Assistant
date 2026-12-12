
from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_main_page_renders():
    """Check that the main application page renders correctly."""

    # Find the project root directory
    project_root = Path(__file__).resolve().parents[1]

    # Construct the path to our Streamlit application
    app_path = project_root / "src" / "dnd_gm_assistant" / "main.py"

    # Run the application in Streamlit's testing environment
    app = AppTest.from_file(str(app_path)).run()

    # Verify that the application rendered correctly
    assert not app.exception
    assert app.title[0].value == "🐉 D&D GM Assistant"
    assert app.header[0].value == "Welcome, Dungeon Master!"
