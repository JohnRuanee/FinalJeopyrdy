from textual.app import ComposeResult
from textual.containers import Vertical, Horizontal
from textual.screen import Screen
from textual.widgets import Static, Button

from questions import FinalQuestionScreen, QuestionScreen
from question_import.ImportQuestions import getQuestions

class NormalScreen(Screen):
    CSS_PATH = "css/question_select.css"

    SCORE = 0
    COUNT = 0

    def __init__(self):
        super().__init__()
        self.ql, self.am, self.fq = getQuestions()

    def compose(self) -> ComposeResult:
        with Vertical():
            yield Static("Score: " + str(self.SCORE), id="score")

            for r in range(5):
                with Horizontal():
                    for c in range(5):
                        yield Button("$" + str(self.ql[r * 5 + c].price), id="i"+str(r * 5 + c), classes="price-button")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        def updateScore(update: int) -> None:
            self.SCORE += update
            self.COUNT += 1

            self.query_one("#score", Static).update("Score: " + str(self.SCORE))

            if self.COUNT == 25:
                self.app.switch_screen(FinalQuestionScreen(self.fq, self.SCORE))

        i = int(event.button.id[1:])
        self.query_one("#" + str(event.button.id), Button).disabled = True
        self.app.push_screen(QuestionScreen(self.ql[i], self.am[i], self.SCORE), updateScore)