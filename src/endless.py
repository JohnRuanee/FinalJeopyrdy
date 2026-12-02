from textual.screen import Screen
from textual.widgets import Static


class EndlessScreen(Screen):
    CSS_PATH = "css/endless"

    def compose(self):
        yield Static("hello")