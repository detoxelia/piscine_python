import random


def gen_player_achievements() -> set[str]:
    achievements: set[str] = {
        'Crafting Genius', 'Strategist', 'World Savior',
        'Speed Runner', 'Survivor', 'Master Explorer', 'Treasure Hunter',
        'Unstoppable', 'First Steps', 'Collector Supreme', 'Untouchable',
        'Sharp Mind', 'Boss Slayer'
        }

    number: int = random.randint(5, 9)
    p_achieve: set[str] = set[str](random.sample(list(achievements), number))

    return p_achieve


def aff_achievements() -> None:
    print("=== Achievement Tracker System ===\n")
    Alice: set[str] = gen_player_achievements()
    print(f"Player Alice: {Alice}")
    Bob: set[str] = gen_player_achievements()
    print(f"Player Bob: {Bob}")
    Charlie: set[str] = gen_player_achievements()
    print(f"Player Charlie: {Charlie}")
    Dylan:  set[str] = gen_player_achievements()
    print(f"Player Dylan: {Dylan}\n")
    all_achievement: set[str] = Alice.union(Bob, Charlie, Dylan)
    print(f"All distinct achievements: {all_achievement}\n")
    common_achievement: set[str] = Alice.intersection(Bob, Charlie, Dylan)
    print(f"Common achievement: {common_achievement}")
    only_alice: set[str] = Alice.difference(Bob, Dylan, Charlie)
    print(f"Only Alice has: {only_alice}")
    only_bob: set[str] = Bob.difference(Alice, Dylan, Charlie)
    print(f"Only Bob has: {only_bob}")
    only_charlie: set[str] = Charlie.difference(Bob, Dylan, Alice)
    print(f"Only Charlie has: {only_charlie}")
    only_Dylan: set[str] = Dylan.difference(Bob, Alice, Charlie)
    print(f"Only Dylan has: {only_Dylan}\n")
    alice_missing: set[str] = all_achievement.difference(Alice)
    print(f"Alice is missing: {alice_missing}")
    bob_missing: set[str] = all_achievement.difference(Bob)
    print(f"Bob is missing: {bob_missing}")
    charlie_missing: set[str] = all_achievement.difference(Charlie)
    print(f"Charlie is missing: {charlie_missing}")
    dylan_missing: set[str] = all_achievement.difference(Dylan)
    print(f"Dylan is missing: {dylan_missing}")


if __name__ == "__main__":
    aff_achievements()
