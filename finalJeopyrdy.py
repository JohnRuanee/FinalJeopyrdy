import random

from textual.app import App, ComposeResult
from textual.containers import Vertical, Vertical, Horizontal
from textual.screen import Screen
from textual.widgets import Footer, Header, Static, Button, Placeholder

from questions.ImportQuestions import getQuestions


class QuestionScreen(Screen):
    def __init__(self, question, al):
        super().__init__()
        self.question = question
        self.al = al

    def compose(self) -> ComposeResult:
        yield Static(self.question.question, classes="title")

        r = random.randint(0, 4)
        for i in range(3):
            if i == r:
                yield Button(self.question.answer, classes="answer-button")
            yield Button(self.al[i], classes="answer-button")




class QuestionSelectScreen(Screen):
    CSS_PATH = "question_select.css"

    ROW = 5
    COL = 5
    ql, am = getQuestions()

    def compose(self) -> ComposeResult:
        score = 1028
        yield Static("Score: " + str(score), id="score")

        # TODO:
        #   library that outputs 25 full array of questions NR


        for r in range(self.ROW):
            for c in range(self.COL):
               yield Button(str(1 + r * 5 + c), id="i"+str(1+c+r*5), classes="price-button")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        i = int(event.button.id[1:])
        self.app.switch_screen(QuestionScreen(self.ql[i], self.am[i]))


class MainScreen(Screen):
    CSS_PATH = "home.css"
    def compose(self) -> ComposeResult:
        with Vertical():
            yield Static("Final Jeopyrdy!", classes="title")
        with Vertical(classes="vert"):
            with Vertical(classes="menu-button-group"):
                yield Button("Normal Mode", id="normalMode", classes="menu-button")
            with Vertical(classes="menu-button-group"):
                yield Button("Endless Mode", classes="menu-button")
            with Vertical(classes="menu-button-group"):
                yield Button("Daily Double", classes="menu-button")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "normalMode":
            self.app.switch_screen(QuestionSelectScreen())



class FinalJeopyrdy(App):
    SCREENS = {
        "Main": MainScreen,
        "QuestionSelect": QuestionSelectScreen,
    }

    def on_mount(self) -> None:
        self.push_screen(MainScreen())


if __name__ == "__main__":
    app = FinalJeopyrdy()
    app.run()