
# **Python Utility Applications — Full Project Documentation**

This repository contains a collection of Python scripts designed to perform various utility tasks, including salary analysis, cat information parsing, folder structure visualization, and a command-line assistant bot. The project also includes sample data files and a requirements file.

---

## **Table of Contents**

* [Overview](#overview)
* [Task 1 — Salary Analyzer](#task-1--salary-analyzer)
* [Task 2 — Cats Information Parser](#task-2--cats-information-parser)
* [Task 3 — Folder Structure Visualizer](#task-3--folder-structure-visualizer)
* [Task 4 — Assistant Bot](#task-4--assistant-bot)
* [Data Files](#data-files)
* [Installation](#installation)
* [Usage](#usage)
* [Dependencies](#dependencies)

---

# **Overview**

This project consists of four independent Python apps and several data files. Each script demonstrates key Python concepts such as error handling, file parsing, recursion, CLI interaction, and input validation.

---

# **Task 1 — Salary Analyzer**


### **Purpose**

Reads a file containing employee names and salaries, calculates the **total** and **average** salary, and handles malformed files safely.

### **Features**

* Reads salary data from a CSV-like text file
* Detects missing or invalid rows
* Calculates total and average salary
* Graceful error handling (empty file, missing file, invalid structure)

### **Key Function**

```python
total_salary(path) -> tuple(total, average)
```

### **Example Input File (`salary_list.txt`)**



```
Alex Korp,3000
Nikita Borisenko,2000
Sitarama Raju,1000
```

### **Example Usage**

```python
result = total_salary("salary_list.txt")
print(result)  # (6000, 2000)
```

---

# **Task 2 — Cats Information Parser**


### **Purpose**

Reads a file containing information about cats and returns a list of dictionaries describing each cat.

### **Features**

* Reads cat ID, name, and age
* Validates file structure
* Returns informative error messages
* Produces a structured list of dictionaries

### **Example Input File (`cats_file.txt`)**



```
60b90c1c13067a15887e1ae1,Tayson,3
60b90c2413067a15887e1ae2,Vika,1
60b90c2e13067a15887e1ae3,Barsik,2
...
```

### **Key Function**

```python
get_cats_info(path) -> list[dict] | str
```

---

# **Task 3 — Folder Structure Visualizer**


### **Purpose**

Recursively prints a visual, colorized tree of folders and files inside a directory.

### **Features**

* Recursively traverses directories
* ANSI colorized output via **colorama**
* Tree-style indentation (`├───`, `└───`)
* Handles permissions and missing paths gracefully

### **Key Function**

```python
iterate_folder(path: Path, branch: str = "")
```

### **Example Output**

```
├───folder1
│   ├───file1.txt
│   └───subfolder
└───folder2
```

---

# **Task 4 — Assistant Bot**


### **Purpose**

A command-line assistant bot that manages a contact book, supports custom commands, prints formatted tables, and validates phone numbers.

### **Features**

* Add, change, and display contacts
* Validate names and phone numbers (`+380XXXXXXXXX`)
* Pretty-printed boxes for help and contact lists
* Centralized command registry for automated help generation
* Graceful handling of invalid input

### **Supported Commands**

| Command             | Action                                          |
| ------------------- | ----------------------------------------------- |
| `hello`             | Greets the user                                 |
| `add NAME PHONE`    | Adds a new contact                              |
| `change NAME PHONE` | Updates an existing contact                     |
| `phone NAME`        | Shows a phone number                            |
| `all`               | Displays all stored contacts in a formatted box |
| `help`              | Shows full command list                         |
| `close` / `exit`    | Quit program                                    |

---

# **Data Files**

### **cats_file.txt** — Cat data



### **salary_list.txt** — Salary data



### **requirements.txt** — Python dependencies



```
colorama==0.4.6
```

Used for colored output in Task 3.

---

# **Installation**

1. Clone repository or download files
2. Ensure Python 3.8+ is installed
3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

# **Usage**

### Run any script individually:

```bash
python task_1.py
python task_2.py
python task_3.py
python task_4.py
```

Each script prints test output or operates interactively.

---

# **Dependencies**

* Python standard library (**os**, **pathlib**, **re**, **datetime**)
* `colorama` (for Task 3 color printing)

Install via:

```bash
pip install colorama
```

---

