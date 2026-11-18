from textual.app import App, ComposeResult
from textual.containers import Vertical, Vertical, Horizontal
from textual.widgets import Footer, Header, Static

class FinalJeopyrdy(App):
    # """A Jeopardy TUI game made using python."""
    #
    # BINDINGS = [("^q", "toggle_dark", "Toggle dark mode")]
    #
    def compose(self) -> ComposeResult:
        CSS_PATH = "home.css"

        def compose(self) -> ComposeResult:
            with Horizontal():
                with Vertical():
                    yield Static()
                with Vertical():
                    yield Static()
                with Vertical():
                    yield Static()
            with Horizontal():
                with Vertical():
                    yield Static()
                with Vertical():
                    with Horizontal(classes="but"):
                        yield Static()
                    with Horizontal(classes="but"):
                        yield Static()
                    with Horizontal(classes="but"):
                        yield Static()
                with Vertical():
                    yield Static()



if __name__ == "__main__":
    app = FinalJeopyrdy()
    app.run()