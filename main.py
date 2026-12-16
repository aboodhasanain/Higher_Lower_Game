import art
import random
import game_data

#Random data
a = random.choice(game_data.data)
a_info = f"{a['name']}, {a['follower_count']}, a {a['description']}, from {a['country']}"

b = random.choice(game_data.data)
b_info = f"{b['name']}, {b['follower_count']}, a {b['description']}, from {b['country']}"

#List to add elemts in it:
list = []
list.append(a_info)
list.append(b_info)
print(list)

#Showing the 2 random elemnts in the list and printing the logos:
print(art.logo)
def comparison():
    print(f"Compare A: {list[0]}")
    print(art.vs)
    print(f"Against B: {list[1]}")
comparison()

#Asking for input-1 and increasing the score::
selection = input("Who has more followers? Type 'A' or 'B': ").upper()
score = 0

#The logic of the game:
def game():
    global a,b,score
    if selection == "A" and a["follower_count"] > b["follower_count"]:
        list.pop(0)
        a = b
        b = random.choice(game_data.data)
        b_info = f"{b['name']}, {b['follower_count']}, a {b['description']}, from {b['country']}"
        list.append(b_info)
        score = score + 1
        return True

    elif selection == "B" and b["follower_count"] > a["follower_count"]:
        list.pop(0)
        a = b
        b = random.choice(game_data.data)
        b_info = f"{b['name']}, {b['follower_count']}, a {b['description']}, from {b['country']}"
        list.append(b_info)
        score = score + 1
        return True

    else:
        print(f"Sorry, that's wrong. Final score: {score}")
        return False

#Loop to keep the game running, until the user answers wrongly:
Condition = game()
while Condition == True:
    print(f"You're right! Current score: {score}.")
    comparison()
    selection = input("Who has more followers? Type 'A' or 'B': ").upper()
    Condition = game()


