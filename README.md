# CLI-based Projects in Python

A collection of useful command-line interface (CLI) applications built with Python. These projects demonstrate various CLI patterns and can be used as learning resources or practical tools.

## Projects

### 1. To-Do List Manager
A simple task management CLI application.

**Features:**
- Add, list, complete, and delete tasks
- Persistent storage using JSON
- Filter by completed/pending tasks

**Location:** `todo_manager/`

**Usage:**
```bash
cd todo_manager
python todo.py add "Buy groceries"
python todo.py list
python todo.py complete 1
```

[Full Documentation](todo_manager/README.md)

---

### 2. File Organizer
Automatically organize files in a directory by their extensions.

**Features:**
- Organize files into categorized folders
- Dry-run mode to preview changes
- Support for multiple file categories (Images, Documents, Videos, etc.)

**Location:** `file_organizer/`

**Usage:**
```bash
cd file_organizer
python file_organizer.py organize ~/Downloads
python file_organizer.py organize ~/Downloads --dry-run
```

[Full Documentation](file_organizer/README.md)

---

### 3. Weather Information CLI
Display weather information for cities around the world (uses mock data).

**Features:**
- Current weather display
- Multi-day forecast
- Support for multiple cities

**Location:** `weather_cli/`

**Usage:**
```bash
cd weather_cli
python weather.py current "New York"
python weather.py forecast London
python weather.py list
```

[Full Documentation](weather_cli/README.md)

---

### 4. Calculator
A command-line calculator with basic and advanced mathematical operations.

**Features:**
- Basic arithmetic (add, subtract, multiply, divide)
- Advanced operations (power, square root, percentage)
- Trigonometric functions (sin, cos, tan)
- Expression evaluation

**Location:** `calculator/`

**Usage:**
```bash
cd calculator
python calculator.py add 5 10 15
python calculator.py power 2 8
python calculator.py eval "2 + 3 * 4"
```

[Full Documentation](calculator/README.md)

---

## Requirements

All projects use Python 3.6+ and require no external dependencies (only Python standard library).

To check your Python version:
```bash
python3 --version
```

## Getting Started

1. Clone this repository:
```bash
git clone https://github.com/hotaruhshs/CLI-based-projects.git
cd CLI-based-projects
```

2. Navigate to any project directory:
```bash
cd todo_manager
```

3. Run the CLI application:
```bash
python todo.py help
```

## Project Structure

```
CLI-based-projects/
├── README.md
├── .gitignore
├── todo_manager/
│   ├── todo.py
│   └── README.md
├── file_organizer/
│   ├── file_organizer.py
│   └── README.md
├── weather_cli/
│   ├── weather.py
│   └── README.md
└── calculator/
    ├── calculator.py
    └── README.md
```

## Contributing

Feel free to fork this repository and add your own CLI projects or improve existing ones!

## License

This project is open source and available for educational purposes.
