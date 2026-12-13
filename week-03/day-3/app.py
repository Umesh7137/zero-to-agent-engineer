# Uses store.py.
#
#   record_visit(path)   load the number at path (0 if nothing there),
#                        add one, save it back, RETURN the new number
#
# Then, behind an if __name__ == "__main__": guard, print:
#
#   Visits: 1
#
# The tests import this file and check nothing prints, then run it and
# check something does. That is what the guard is for.




import store


def record_visit(path):
    """Load visit count, increase it by one, save it, and return it."""
    count = store.load(path, 0)
    count += 1
    store.save(path, count)
    return count


if __name__ == "__main__":
    visits = record_visit("visits.txt")
    print(f"Visits: {visits}")
