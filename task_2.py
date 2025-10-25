
def get_cats_info(path):
    cats = []

    # Try to open the file and read it
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                # Raise Exception if file doesn't exist
                if not line:
                    raise Exception
                # Raise ValueError if file sctructure is invalid
                elif "," not in line:
                    raise ValueError
                else:
                    # Split the line based on a comma, create a list with nested dicts 
                    # Each dict represent a cat with id, name and age keys
                    id, name, age = line.strip().split(",")
                    cat = {}
                    cat["id"], cat["name"], cat["age"] = id, name, age
                    cats.append(cat)

            return cats
        
    # Catch exceptions and return corresponding error message
    except FileNotFoundError:
        return "File doesn't exist. Try another path."
    except ValueError:
        return "File structure is invalid. Please fix it to carry on."
    except Exception as e:
        return "File is empty."
 
# Example usage
cats_info = get_cats_info("cats_file.txt")
print(cats_info)
