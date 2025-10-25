
def total_salary(path):
    total_salary = 0
    developers = 0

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
                    # Split the line based on a comma, adds total_salary amount and counts developers quantity
                    name, salary = line.strip().split(",")
                    total_salary += int(salary)
                    developers += 1

            # Count average salary
            average_salary = total_salary // developers

            # Return results as a tuple 
            return (total_salary, average_salary)
        
    # Catch exceptions and return corresponding error message
    except FileNotFoundError:
        print("File doesn't exist. Try another path.")
        return (None, None)
    except ValueError:
        print("File structure is invalid. Please fix it to carry on.")
        return (None, None)
    except Exception as e:
        print("File is empty.")
        return (None, None)


# Example usage
test = total_salary("salary_list.txt")
if test != (None, None):
    total, average = test
    print(f"Total salary is {total}, average salary is {average}.")

   