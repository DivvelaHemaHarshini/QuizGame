# Just incase you need some emojis, you can copy these: ✅ ❌ 😒 👋
from play_quiz import play_quiz
from leaderboard import display_leaderboard
global_leaderboard = []
def main():
    while True:
        print("Quiz Game")
        print("1.Play Quiz\n2.View Leaderboard\n3.Exit")
        choice=input("Enter your choice").strip()
        #Get users choice
        if choice =='1':
            play_quiz(global_leaderboard)
        
        #View leaderboard
        elif choice =="2":
            display_leaderboard(global_leaderboard)
        elif choice=="3":
            print("Goodbye!! 👋 Enjoy the rest of your day")        
            break
        else:
            print("Invalid choice. Please try again")
if __name__=="__main__":
    main()