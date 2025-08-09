from .question_bank import question_bank
def choose_category():
    print("\n Available categories")
    # print(question_bank.keys())
    for category in question_bank.keys():
        print(f"{category}")

    while True:
        category=input("Choose a category:").strip().capitalize()
        if category not in question_bank:
            print("Invalid category!Please choose again")
        else:
            break

    return question_bank[category] 

def display_question(question,i,total_questions):
      print(f"\n Question {i} of {total_questions}:{question["question"]}")
      for choice in question["choices"]:
          print(choice)