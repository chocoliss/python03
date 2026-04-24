import random


def gen_player_achievements() -> set:
    achievements = [
        'Crafting Genius', 'World Savior', 'Master Explorer',
        'Collector Supreme', 'Untouchable', 'Boss Slayer',
        'Strategist', 'Unstoppable', 'Speed Runner', 'Survivor',
        'Treasure Hunter', 'First Steps', 'Sharp Mind'
    ]

    count = random.randint(1, len(achievements))
    return set(random.sample(achievements, count))


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")

    alice = gen_player_achievements()
    print(f"Player Alice: {alice}")

    bob = gen_player_achievements()
    print(f"Player Bob: {bob}")

    charlie = gen_player_achievements()
    print(f"Player Charlie: {charlie}")

    dylan = gen_player_achievements()
    print(f"Player Dylan: {dylan}\n")

    union = alice.union(bob).union(charlie).union(dylan)
    print(f"All distinct achievements: {union}\n")

    inter = alice.intersection(bob).intersection(charlie).intersection(dylan)
    print(f"Common achievements: {inter}\n")

    rare_alice = alice.difference(bob).difference(charlie).difference(dylan)
    print(f"Only Alice has: {rare_alice}")

    rare_bob = bob.difference(alice).difference(charlie).difference(dylan)
    print(f"Only Bob has: {rare_bob}")

    rare_charlie = charlie.difference(alice).difference(bob).difference(dylan)
    print(f"Only Charlie has: {rare_charlie}")

    rare_dylan = dylan.difference(alice).difference(bob).difference(charlie)
    print(f"Only Dylan has: {rare_dylan}\n")

    print(f"Alice is missing: {union.difference(alice)}")
    print(f"Bob is missing: {union.difference(bob)}")
    print(f"Charlie is missing: {union.difference(charlie)}")
    print(f"Dylan is missing: {union.difference(dylan)}\n")
