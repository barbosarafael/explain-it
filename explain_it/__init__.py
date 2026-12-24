"""explain-it: turns a question into a visual HTML lesson."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

WINDOWS = os.name == "nt"

# screens (min, max), questions, of which at the end
SIZES = {"short": (5, 7, 1, 1), "medium": (10, 14, 3, 1), "full": (20, 24, 5, 3)}
