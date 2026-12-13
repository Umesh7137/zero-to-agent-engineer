"""JSON storage.

    save_data(path, data)               write data as JSON
    load_data(path, default=None)       read it back, or return default if the
                                        file is MISSING or DAMAGED

Two different exceptions to catch. Find both.
"""




import json


def save_data(path, data):
    """Save data into a JSON file."""
    with open(path, "w") as file:
        json.dump(data, file)


def load_data(path, default=None):
    """Load JSON data or return default if the file is missing or damaged."""
    try:
        with open(path, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return default

    except json.JSONDecodeError:
        return default


# Example usage
data = {
    "name": "Ana",
    "age": 25,
    "marks": [90, 85, 95]
}

save_data("data.json", data)

result = load_data("data.json")
print(result)

print(load_data("missing.json", {}))
