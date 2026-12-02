import random

from src.questions.ImportQuestions import Questions

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    q = Questions()
    count = 0
    score = 0
    lives = 3

    while lives >= 0:
        count += 1
        if count % 25 == 0:
            print('FINAL JEPYRDY!!!')
            print(str(count) + ' | ' + str(score) + ' | ' + str(lives))

            rand = random.randrange(0, len(q.final_questions))
            print(q.final_questions[rand].question)
            print('Correct: ' + q.final_questions[rand].answer)

            a = input('Answer: ')
            if a == q.final_questions[rand].answer:
                print('Correct!')
                score *= 2
            else:
                print('Wrong!')
                print('Correct: ' + q.final_questions[rand].answer)
                score *= 2

            q.final_questions.pop(rand)

            lives = 3
        else:
            rand = random.randrange(0, len(q.questions))
            print(str(count) + ' | ' + str(score) + ' | ' + str(lives))
            print(q.questions[rand].price)

            print(q.questions[rand].question)
            print('Correct: ' + q.questions[rand].answer)

            a = input('Answer: ')
            if a.lower() == q.questions[rand].answer.lower():
                print('Correct!')
                score += q.questions[rand].price
            else:
                print('Wrong!')
                print('Correct: ' + q.questions[rand].answer)
                lives -= 1
            q.questions.pop(rand)


