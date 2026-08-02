import random
missions = [
    "🧦Recover a sock from Jupiter.",
    "🦀Prevent feathered crabs from committing tax evasion.",
    "🐈Pet every alien cat in the galaxy.",
    "🐙Convince an octopus civilisation not to invent nuclear warfare.",
    "🌑Catch a runaway moon.",
    "🦥Find who gave the sloths geology textbooks.",
    "Do not trip today.",
    "🪐Fix a planet by being adorable.",
    "🪵Collect 100 space sticks.",
    "☄️Escort a tiny comet back home."
]
mission = random.choice(missions)
print("==========================")
print("🐺 WOLFIE'S DAILY MISSION 🐺")
print("==========================")
print()
print(mission)
print()
villains = [
    "🌏Gravity",
    "🪿A suspiciously intelligent goose",
    "🦀A feathered tax crab",
    "🌠A rogue asteroid",
    "⌨️A keyboard cable",
    "🌵An angry sentient cactus",
    "🍌A slippery banana peel",
    "🐿️A quantum squirrel"
]
villain = random.choice(villains)
print("==========================")
print("Today's Villain:")
print("==========================")
print(villain)
difficulty = random.randint(1,10)
print(f"⚠️ Threat Level: {difficulty}/10")
print()
outcomes = [
    "Mission Successful!",
    "Mission Failed but wolfie's cuteness lawfully makes it a success.",
    "Wolfie accidentally saved the galaxy...with his cuteness again.",
    "Wolfie got distracted by butterflies.",
    "The mission completed itself because Wolfie was too cute.",
    "A feathered crab stole the mission report.",
    "Wolfie tripped... but somehow fixed everything."
]
outcome = random.choice(outcomes)
print("==========================")
print("✨ MISSION OUTCOME ✨")
print("==========================")
print()
print(outcome)
print()
achievements = [
    "Space Helmet🧑🏻‍🚀",
    "Professional Zoomies",
    "Master Planet Fixer",
    "Galaxy's Goodest Boy",
    "Chief Stick Collector🪵"
]
print()
achievement = random.choice(achievements)
print("==========================")
print("🩵 ACHIEVEMENT UNLOCKED 🩵")
print("==========================")
print(achievement)
print()
happiness = random.randint(100,200)
energy = random.randint(200, 1000)
trips = random.randint(10, 30)
print()
print("🐾 Wolfie's Stats🐾 :")
print(f"☺️Happiness: {happiness} %")
print(f"⚡Energy: {energy} %")
print(f"💥Trips: {trips}")
print("🐺 Wolfie requests exactly 10 mandatory pets.")
print("(Additional pets are strongly encouraged.)")