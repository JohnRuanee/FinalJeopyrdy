from question_import.ImportQuestions import getQuestions

class Endless:
    def __init__(self):
        self.lives = None
        self.index = None
        self.SCORE = 0
        self.fq = None
        self.am = None
        self.ql = None
        self.getNewQuestionList()

    def getNewQuestionList(self):
        self.ql, self.am, self.fq = getQuestions()

        self.index = 0
        self.lives = 3
