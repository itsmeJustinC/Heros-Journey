from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.screen import Screen, ModalScreen
from textual.containers import Vertical, Horizontal
from textual.widgets import Header, Footer, Static, Button, RichLog, Input
from textual_image.widget import HalfcellImage, UnicodeImage
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TCSS_PATH = os.path.join(BASE_DIR, "static", "styles")
IMAGES_PATH = os.path.join(BASE_DIR, "static", "images")