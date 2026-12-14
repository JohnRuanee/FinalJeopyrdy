import random
import time

from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.screen import Screen, ModalScreen
from textual.widgets import Static, Input, Button

import finalJeopyrdy
from endless import Endless


class FinalQuestionScreen(Screen):
    CSS_PATH = "css/question.css"

    def __init__(self, question, score, endless = None):
        super().__init__()
        self.question = question
        self.SCORE = score
        self.endless = endless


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

        if self.endless:
            self.endless.getNewQuestionList()
            self.app.switch_screen(QuestionScreen(self.endless.ql[0], self.endless.am[0], self.SCORE, self.endless))
        else:
            self.app.switch_screen(ResultScreen(self.SCORE, 'n'))

class ResultScreen(Screen):
    CSS_PATH = "css/result.css"
    def __init__(self, score, t):
        super().__init__()
        self.score = score
        self.type = t

    def compose(self) -> ComposeResult:
        with Vertical():
            yield Static("FINAL SCORE: " + str(self.score), id="final-score")
            if self.type == "d":
                yield Button("Continue", id="menu-button")
            else:
                yield Input(placeholder="Name", id="name")


    def on_input_submitted(self, event: Input.Submitted) -> None:
        val = event.input.value

        match self.type:
            case 'n':
                try:
                    with open("../leaderboards/normal_leaderboard.txt", "r") as f:
                        s = []
                        for l in f.readlines():
                            if l != '\n':
                                s.append(l.split(", "))

                        s.append([val, self.score])
                        s.sort(key=lambda x: int(x[1]), reverse=True)
                except:
                    pass
                with open("../leaderboards/normal_leaderboard.txt", "w") as f:
                    for l in s:
                        f.write(f"{l[0]}, {l[1]}\n")
            case 'e':
                try:
                    with open("../leaderboards/endless_leaderboard.txt", "r") as f:
                        s = []
                        for l in f.readlines():
                            if l != '\n':
                                s.append(l.split(", "))

                        s.append([val, self.score])
                        s.sort(key=lambda x: int(x[1]), reverse=True)
                except:
                    pass
                with open("../leaderboards/endless_leaderboard.txt", "w") as f:
                    for l in s:
                        f.write(f"{l[0]}, {l[1]}\n")
            case 'd':
                with open("../leaderboards/daily_leaderboard.txt", "w") as f:
                    f.write(f"{self.score}, ")
                    f.write(time.strftime("%Y, %m, %d", time.gmtime()))

        self.app.pop_screen()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "menu-button":
            with open("../leaderboards/daily_leaderboard.txt", "r") as f:
                l = f.readline()
                l = l.split(", ")
            with open("../leaderboards/daily_leaderboard.txt", "w") as f:
                f.write(f"{self.score}, ")
                f.write(time.strftime("%Y, %m, %d", time.gmtime()))
            self.app.pop_screen()


class QuestionScreen(ModalScreen[int]):
    CSS_PATH = "css/question.css"

    def __init__(self, question, al, score, endless = None, daily = False):
        super().__init__()
        self.question = question
        self.al = al
        self.SCORE = score
        self.endless = endless
        self.daily = daily


    def compose(self) -> ComposeResult:
        with Horizontal():
            yield Static(f"Category: {self.question.category}", classes="top-bar", id="cat")

            if self.endless:  yield Static(f"Lives: {self.endless.lives}", classes="top-bar", id="liv")

            yield Static(f"Score: {self.SCORE}", classes="top-bar", id="scr")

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

        if self.endless:
            self.endless.index += 1
            if event.button.id != "correct":
                self.endless.lives -= 1
            else:
                self.SCORE += self.question.price

            if self.endless.index == 25 and self.endless.lives > 0:
                self.app.switch_screen(FinalQuestionScreen(self.endless.fq, self.SCORE, self.endless))
            elif self.endless.lives > 0:
                self.app.switch_screen(QuestionScreen(self.endless.ql[self.endless.index], self.endless.am[self.endless.index], self.SCORE, self.endless))
            else:
                self.app.switch_screen(ResultScreen(self.SCORE, 'e'))
        elif self.daily:
            self.app.switch_screen(ResultScreen(int(self.SCORE) * 2, 'd'))
        else:
            if event.button.id == "correct":
                self.dismiss(self.question.price)
            else:
                self.dismiss(0)

