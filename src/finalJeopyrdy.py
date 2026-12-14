import time

from textual import events
from textual.app import App

from normal import *
from endless import *


class MainScreen(Screen):

    def __init__(self):
        super().__init__()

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
                with open("../leaderboards/daily_leaderboard.txt", "r") as f:
                    l = f.readline()

                    if time.strftime("%Y, %m, %d", time.gmtime()) in l:
                        yield Button("Daily Double", id="daily-button", classes="menu-button", disabled=True)
                    else:
                        yield Button("Daily Double", id="daily-button", classes="menu-button")


    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "normal-button":
            self.app.push_screen(NormalScreen())
        if event.button.id == "endless-button":
            endless = Endless()
            self.app.push_screen(QuestionScreen(endless.ql[0], endless.am[0], 0, endless))
        if event.button.id == "daily-button":
            ql, am, fq = getQuestions()
            with open("../leaderboards/daily_leaderboard.txt", "r") as f:
                self.app.push_screen(QuestionScreen(ql[0], am[0], f.readline().split(", ")[0], daily = True))

    def on_screen_resume(self, event: events.ScreenResume) -> None:
        self.refresh(recompose=True)

class FinalJeopyrdy(App):
    def on_mount(self) -> None:
        self.push_screen(MainScreen())


if __name__ == "__main__":
    app = FinalJeopyrdy()
    app.run()