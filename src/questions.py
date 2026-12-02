import random

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.screen import Screen, ModalScreen
from textual.widgets import Static, Input, Button

from finalJeopyrdy import MainScreen


class FinalQuestionScreen(Screen):
    CSS_PATH = "css/question.css"

    def __init__(self, question, score):
        super().__init__()
        self.question = question
        self.SCORE = score


    def compose(self) -> ComposeResult:
        with Vertical():
            yield Static(self.question.question, classes="question")
            yield Static(self.question.answer, classes="question")

        with Vertical():
            yield Input(placeholder="Answer", id="answer")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        val = event.input.value
        if val.lower() in self.question.answer.lower():
            self.SCORE *= 2
        self.app.switch_screen(ResultScreen(self.SCORE))

class ResultScreen(Screen):
    CSS_PATH = "css/result.css"
    def __init__(self, score):
        super().__init__()
        self.score = score

    def compose(self) -> ComposeResult:
        with Vertical():
            yield Static("FINAL SCORE: " + str(self.score), id="final-score")
            yield Button("Continue", id="menu-button")



    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "menu-button":
            self.app.switch_screen(MainScreen())


class QuestionScreen(ModalScreen[int]):
    CSS_PATH = "css/question.css"

    def __init__(self, question, al):
        super().__init__()
        self.question = question
        self.al = al

    def compose(self) -> ComposeResult:
        with Vertical():
            yield Static(self.question.question, classes="question")

        with Vertical():
            r = random.randrange(0, 3)
            for i in range(3):
                if i == r:
                    with Vertical():
                        yield Button(self.question.answer,id="correct", classes="answer-button")
                with Vertical():
                    yield Button(self.al[i],id="incorrect" + str(i), classes="answer-button")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "correct":
            self.dismiss(self.question.price)
        else:
            self.dismiss(0)