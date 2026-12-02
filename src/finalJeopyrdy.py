from textual.app import App, ComposeResult
from textual.containers import Vertical
from textual.screen import Screen
from textual.widgets import Static, Button

from normal import NormalScreen
from endless import EndlessScreen


class MainScreen(Screen):
    CSS_PATH = "css/home.css"
    def compose(self) -> ComposeResult:
        with Vertical():
            yield Static("Final Jeopyrdy!", classes="title")
        with Vertical(classes="vert"):
            with Vertical(classes="menu-button-group"):
                yield Button("Normal Mode", id="normal-button", classes="menu-button")
            with Vertical(classes="menu-button-group"):
                yield Button("Endless Mode", id="endless-button", classes="menu-button")
            with Vertical(classes="menu-button-group"):
                yield Button("Daily Double", id="daily-button", classes="menu-button")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "normal-button":
            self.app.push_screen(NormalScreen())
        if event.button.id == "endless-button":
            self.app.push_screen(EndlessScreen())
        if event.button.id == "daily-button":
            self.app.push_screen(NormalScreen())

class FinalJeopyrdy(App):
    def on_mount(self) -> None:
        self.push_screen(MainScreen())


if __name__ == "__main__":
    app = FinalJeopyrdy()
    app.run()