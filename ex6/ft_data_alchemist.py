import random

if __name__ == "__main__":
    print("=== Game Data Alchemist ===")

    players = [
        'Alice', 'bob', 'Charlie', 'dylan',
        'Emma', 'Gregory', 'john', 'kevin', 'Liam'
    ]

    print(f"Initial list of players: {players}")

    capitalized = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {capitalized}")

    only_capitalized = [name for name in players if name[0].isupper()]
    print(f"New list of capitalized names only: {only_capitalized}")

    score_dict = {
        name: random.randint(1, 1000)
        for name in capitalized
    }
    print(f"Score dict: {score_dict}")

    total = 0
    for score in score_dict.values():
        total += score

    average = total / len(score_dict)
    print(f"Score average is {round(average, 2)}")
    print(capitalized[0])
    high_scores = {
        name: score_dict[name]
        for name in capitalized
        if score_dict[name] > average
    }
    print(f"High scores: {high_scores}")
