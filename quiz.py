
questions = ["How many world cups have Brazil won?",
"Who is the all-time top scorer in the Premier League?", 
"How many Premier League titles has Manchester United won?",
"How many UCL titles has Real Madrid won?",
"Which club won the last 2 UCL finals?"]

answers = ["5", "Alan Shearer", "20", "15", "Paris Saint-Germain"]


def ask(question, correct_answer):
    print(question)

    user_answer = input("Your answer: ")

    if user_answer.strip().lower() == str(correct_answer).strip().lower():
        print("Correct")
        return True
    else:
        print("Wrong")
        return False


def play():
    score = 0

    for i in range(len(questions)):
        result = ask(questions[i], answers[i])

        if result == True:
            score = score + 1

    print("You scored " + str(score) + " out of " + str(len(questions)))

    if score >= 3:
        print("Congratulations! You passed the quiz.")
    else:
        print("Sorry! You failed the quiz.")


play()
