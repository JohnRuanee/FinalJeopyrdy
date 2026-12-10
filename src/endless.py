from textual.screen import Screen
from textual.widgets import Static

from question_import.ImportQuestions import getQuestions
from questions import QuestionScreen

class Endless():
    def __init__(self, ql, am, fq):
        self.SCORE = 0
        self.index = 0
        self.lives = 3

        self.ql = ql
        self.am = am
        self.fq = fq


class EndlessScreen(Screen):
    CSS_PATH = "css/endless.css"

    def on_mount(self):
        ql, am, fq = getQuestions()
        endless = Endless(ql, am, fq)
        self.app.switch_screen(QuestionScreen(ql[0], am[0], 0, endless))