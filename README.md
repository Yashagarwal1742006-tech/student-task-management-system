# TaskFlow – Student Task Management System

A modern web-based task management application built using **Python, Flask, HTML, CSS, and JavaScript** to help students organize, manage, and track their academic activities efficiently.

## Project Overview

TaskFlow is a student-focused task management application that provides a centralized dashboard for managing academic tasks. It allows users to create tasks, monitor their status, mark tasks as completed, and remove tasks when they are no longer required.

The application features a modern dashboard interface with task statistics and a simple workflow for managing daily academic responsibilities.

## Key Features

- **Add Tasks:** Create new academic tasks.
- **View Tasks:** Display all available tasks on the dashboard.
- **Complete Tasks:** Update task status when work is finished.
- **Delete Tasks:** Remove tasks that are no longer needed.
- **Task Statistics:** View total, pending, and completed task counts.
- **Interactive Interface:** JavaScript-based form validation.
- **Database Integration:** Store and manage task records using SQLite.
- **Modern Dashboard:** Dark-themed interface with responsive styling.


## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Flask-SQLAlchemy | Database integration and ORM |
| SQLite | Database management |
| HTML5 | Webpage structure |
| CSS3 | Styling and responsive design |
| JavaScript | Client-side form validation and interactions |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
student-task-management-system/
│
├── app/
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── script.js
│   │
│   ├── templates/
│   │   └── dashboard.html
│   │
│   ├── __init__.py
│   ├── models.py
│   └── routes.py
│
├── .gitignore
├── README.md
├── requirements.txt
└── run.py
```

## Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/Yashagarwal1742006-tech/student-task-management-system.git
```

### 2. Navigate to the project directory

```bash
cd student-task-management-system
```

### 3. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python run.py
```

### 6. Open the application

Visit the following address in your browser:

```text
http://127.0.0.1:5000
```

## Future Enhancements

- Task search and status filtering.
- Student registration and authentication.
- Task deadlines and priority management.
- MySQL database integration.
- Additional dashboard analytics.

## Internship Details

- **Organization:** YuvaIntern
- **Role:** Software Engineering Trainee
- **Project:** Student Task Management System

## Author

**Yash Agarwal**

GitHub: [Yashagarwal1742006-tech](https://github.com/Yashagarwal1742006-tech)
