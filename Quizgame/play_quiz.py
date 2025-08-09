from questions import choose_category, display_question
import time
from random import shuffle
from math import ceil
from leaderboard import update_leaderboard

def calculate_score(time_taken,diffiulty_level):
    ''' base_sore=0

    if diffiulty_level=="easy":
        base_sore=10
    elif diffiulty_level=="medium":
        base_sore=20
    elif diffiulty_level=="hard":
        base_sore=30
    '''
    base_score=(10 if diffiulty_level=="easy" else 20 if diffiulty_level=="medium" else 30)
    time_bonus=max(0,15-ceil(time_taken))
    return base_score + time_bonus
def play_quiz(leaderboard:list):
    category_questions = choose_category()
    shuffle(category_questions)
    correct_answer=0
    user_score=0
    total_questions = len(category_questions)

    for i, question in enumerate(category_questions, start=1):
        #display the question
        display_question(question, i, total_questions)

        # ✅ Start the timer
        start_time = time.time()

        user_answer = input("Your answer (A/B/C/D) or type 'hint' for help: ").strip().upper()
        #display hint at user request
        if user_answer=='HINT':
            print(f"hint {question["hint"]}")
            user_answer=input("Now provide your answer").strip().upper()

        while user_answer not in ["A","B","C","D"]:
            user_answer=input("Invalid input.Please enter A,B,C,D:").strip().upper()

        # ✅ End the timer
        time_taken = time.time() - start_time
        if time_taken>30:
            print("Hey!!! You ran out of time🤐.The correct answer was {question['answer']}")
        

        elif user_answer==question["answer"]:
            print('Corret ✅')
            correct_answer+=1
            user_score+=calculate_score(time_taken,question["difficulty"])
        else:
            print(f"❌ Wrong answer The correct answer was {question['answer']}")
        # print(f"⏱️ Time taken: {round(time_taken, 2)} seconds")
        # print(f" Your answer: {user_answer}")
    print(f"You answered {correct_answer} out of {total_questions} questions correctly.")
    print(f"Your score is {user_score} points.")

    #update the leaderboard
    name=input('Enter your name for the leaderboard: ').strip()
    update_leaderboard(leaderboard,name, user_score)