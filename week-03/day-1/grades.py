"""Grade calculations. Return, do not print.

    letter_grade(score)                     "A" >=90, "B" >=80, "C" >=70, "D" >=60, else "F"
    average(scores)                         mean of a list, rounded to 1dp
    highest(scores)                         the biggest score
    count_passing(scores, threshold=60)     how many are at or above the threshold
"""



def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def average(scores):
    return round(sum(scores) / len(scores), 1)


def highest(scores):
    return max(scores)


def count_passing(scores, threshold=60):
    count = 0
    for score in scores:
        if score >= threshold:
            count += 1
    return count


# Example usage
students = [95, 85, 72, 60, 45]

print("Grade:", letter_grade(95))
print("Average:", average(students))
print("Highest:", highest(students))
print("Passing Students:", count_passing(students))
