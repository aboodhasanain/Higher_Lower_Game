import art
import random
import game_data

#Random data
def randomising()
    a = random.choice(game_data.data)
    print(f"Compare A: {a['name']}, a {a['description']}, from {a['country']}")

    b = random.choice(game_data.data)
    print(f"Compare A: {a['name']}, a {a['description']}, from {a['country']}")
    
randomising