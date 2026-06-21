# Task Tracker CLI

Project URL: https://roadmap.sh/projects/task-tracker

A simple command-line Task Tracker application built with Python.
# Task Tracker CLI

A simple command-line Task Tracker application built with Python. This project allows users to manage tasks directly from the terminal and stores task data in a JSON file.

## Features

* Add a new task
* Update an existing task
* Delete a task
* Mark a task as in progress
* Mark a task as done
* List all tasks
* List tasks by status:

  * todo
  * in-progress
  * done

## Project Structure

```text
Task_Tracker/
│
├── main.py
├── tasks.json
│
├── services/
│   └── task_service.py
│
└── utils/
    └── storage.py
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd Task_Tracker
```

Ensure Python 3 is installed:

```bash
python --version
```

## Usage

### Add a Task

```bash
python main.py add "Buy groceries"
```

### Update a Task

```bash
python main.py update 1 "Buy groceries and cook dinner"
```

### Delete a Task

```bash
python main.py delete 1
```

### Mark Task as In Progress

```bash
python main.py mark-in-progress 1
```

### Mark Task as Done

```bash
python main.py mark-done 1
```

### List All Tasks

```bash
python main.py list
```

### List Completed Tasks

```bash
python main.py list done
```

### List Pending Tasks

```bash
python main.py list todo
```

### List In-Progress Tasks

```bash
python main.py list in-progress
```

## Task Format

Tasks are stored in `tasks.json` with the following structure:

```json
{
    "id": 1,
    "description": "Buy groceries",
    "status": "todo",
    "createdAt": "2026-06-21T12:00:00",
    "updatedAt": "2026-06-21T12:00:00"
}
```

## Technologies Used

* Python
* JSON
* File Handling
* Command Line Interface (CLI)

## Learning Outcomes

This project helped practice:

* Python functions
* File handling
* JSON data storage
* Modular project structure
* Command-line arguments
* CRUD operations

## Author

Sai Pavan Mudrakola
