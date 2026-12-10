students = [
    {"name": "Ana", "score": 92},
    {"name": "Benjamin", "score": 78},
    {"name": "Cara", "score": 85},
    {"name": "Dev", "score": 65},
]

# Print:
#   NAME         SCORE
#   ------------------
#   Ana             92
#   Benjamin        78
#   Cara            85
#   Dev             65
#   ------------------
#   Average:      80.0
#
# Names left in 12, scores right in 6. Rules are 18 dashes.
# Work the average out - do not type 80 anywhere.


students = [
    {"name": "Ana", "score": 92},
    {"name": "Benjamin", "score": 78},
    {"name": "Cara", "score": 85},
    {"name": "Dev", "score": 65}
]

total = 0

print("NAME         SCORE")
print("------------------")

for s in students:
    print(s["name"].ljust(12), str(s["score"]).rjust(6))
    total = total + s["score"]

print("------------------")

average = total / len(students)

print("Average:     ", round(average, 1))
