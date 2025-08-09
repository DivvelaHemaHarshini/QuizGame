def update_leaderboard(leaderboard,name, user_score):
   leaderboard.append({"name": name, "score": user_score})
   leaderboard.sort(reverse=True,key=lambda user:user["score"])

def display_leaderboard(leaderboard):
   print("\n----Leaderboard----:")
   for rank,user in enumerate(leaderboard,start=1):
      print(f"{rank}.{user['name']}-{user['score']} points")