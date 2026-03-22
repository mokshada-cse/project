import random
subjects = [
    "Sharaukh Khan",
    "Virat Kohli",
    "A Mumbai Cat",
    "A Group Of Monkeys",
    "Nirmala sitraman",
    "Prime Minister Modi",
    "Autorishaw fron delhi",
]
actions = [
    "launches",
    "cancels",
    "dances with",
    "declares war on",
    "orders",
    "celebrates",
]
places_or_thing = [
    "red fort",
    "mumbai local train",
    "ganga ghat",
    "during ipl match",
    "India gate",
]

while True:
    subjects = random.choice(subjects)
    actions = random.choice(actions)
    places_or_thing = random.choice(places_or_thing)

    headline = f"BREAKING NEWS: {subjects} {actions} {places_or_thing} "
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no)").strip().lower
    if user_input == "no":
        break

    print("\nThanks for using the fake news headline genreator haVe a fun day")

