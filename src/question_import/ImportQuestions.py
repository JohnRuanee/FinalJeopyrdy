import csv
import random
import time


class Question:
    def __init__(self, ID, date, type, category, price, question, answer):
        self.ID = ID
        self.date = date
        self.type = type
        self.category = category
        self.price = price
        self.question = question
        self.answer = answer

    # def __str__(self):
    #     return str(self.ID) + " " + str(self.date) + " " + str(self.type) + " " + str(self.category) + " " + str(self.price) + " " + str(self.question) + " " + str(self.answer)

    def __eq__(self, other):
        return self.ID == other.ID

    def eqID(self, other):
        return self.ID == other




class Questions:
    questions = []
    final_questions = []

    price_questions = {}
    category_questions = {}

    def __init__(self):
        with open("question_import/JEOPARDY_CSV.csv", "r") as f:
            count = 0
            f_count = 0
            reader = csv.reader(f)
            for row in reader:

                if "href" in row or ' Air Date' in row or 'None' in row:
                    if 'final' not in row[2].lower():
                        continue
                if "final" in row[2].lower():
                    self.final_questions.append(Question(f_count, row[1], row[2], row[3], 0, row[5], row[6]))
                    f_count += 1
                else:
                    self.questions.append(Question(count, row[1], "Jeopardy!", row[3], int(row[4][1:].replace(",", '')), row[5], row[6]))
                    count += 1

            self.qCount = count

        for q in self.questions:
            if self.price_questions.get(q.price):
                self.price_questions[q.price].append(q.ID)
            else:
                self.price_questions.update({q.price: [q.ID]})
            if self.category_questions.get(q.category):
                self.category_questions[q.category].append(q.ID)
            else:
                self.category_questions.update({q.category: [q.ID]})



def getQuestions():
    q = Questions()
    ql = []
    i = 0

    random.seed(time.time())

    while i < 25:
        rand = random.randrange(0, q.qCount)
        nq = q.questions[rand]
        if len(q.category_questions[nq.category]) < 4:
            i -= 1
            continue

        for qu in ql:
            if qu == nq:
                i -= 1
                continue
        ql.append(nq)
        i+=1

    am = []
    for qu in ql:
        al = []
        random.shuffle(q.category_questions[qu.category])

        b = 0
        for i in range(3):
            if qu.eqID(q.category_questions[qu.category][i + b]):
                b = 1
            al.append(q.questions[q.category_questions[qu.category][i + b]].answer)
        am.append(al)

    fi = random.randrange(0, len(q.final_questions))
    fq = q.final_questions[fi]

    return ql, am, fq
