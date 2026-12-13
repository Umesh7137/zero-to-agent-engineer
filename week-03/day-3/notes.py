"""Plain-text line storage.

    save_lines(path, lines)     write each item on its own line, replacing the file
    load_lines(path)            list of lines with no newline chars, or [] if missing
    append_line(path, line)     add one line at the end, keeping what was there
"""




def save_lines(path, lines):
    """Write each item on its own line, replacing existing file content."""
    with open(path, "w") as file:
        for line in lines:
            file.write(line + "\n")


def load_lines(path):
    """Load lines from a file without newline characters, or return []."""
    try:
        with open(path, "r") as file:
            return [line.rstrip("\n") for line in file]
    except FileNotFoundError:
        return []


def append_line(path, line):
    """Add one line to the end of a file."""
    with open(path, "a") as file:
        file.write(line + "\n")


# Example usage
save_lines("data.txt", ["Apple", "Banana", "Mango"])

print(load_lines("data.txt"))

append_line("data.txt", "Orange")

print(load_lines("data.txt"))
