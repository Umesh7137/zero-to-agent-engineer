# A program, not a library. Top-level code is fine here.
#
# Ask "Age: " over and over until they give a valid one (0 to 130).
# Print the problem each time and ask again.
#
#   abc  ->  That is not a number. Try again.
#   200  ->  Age must be between 0 and 130. Try again.
#   30   ->  Thanks, you are 30.



while True:
    try:
        age = int(input("Age: "))

        if age < 0 or age > 130:
            print("Age must be between 0 and 130. Try again.")
        else:
            print(f"Thanks, you are {age}.")
            break

    except ValueError:
        print("That is not a number. Try again.")
