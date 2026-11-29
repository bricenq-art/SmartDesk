# SmartDesk

AI-Assisted IT Help Desk and Support Ticket Management System

## Project Overview

SmartDesk is a web-based application designed to assist users with common technical problems. It uses natural language processing to analyze technical issue descriptions, identify relevant support categories, and recommend troubleshooting procedures.

The application also provides a support ticket management system that allows users to create, search, filter, and update technical support requests.

SmartDesk was developed as an AI-Assisted Software Development Project to demonstrate practical software engineering principles and the integration of artificial intelligence throughout the software development lifecycle.

## Features

- AI-assisted technical issue classification
- Automated troubleshooting recommendations
- Technical issue similarity scoring
- Automatic priority assignment
- Support for ten technical issue categories
- Support ticket creation and management
- Ticket search and status filtering
- Ticket status updates
- Persistent SQLite database storage
- Responsive dark-themed interface
- Input validation and error handling
- Automated software testing

## Supported Issue Categories

- Networking
- Performance
- Hardware
- Display
- Account Access
- Software
- Printing
- Audio
- Storage
- Cybersecurity

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| HTML5 | User interface structure |
| CSS3 | Responsive interface styling |
| SQLite | Persistent database storage |
| Scikit-learn | Natural language processing |
| Pytest | Automated software testing |
| Git and GitHub | Source control |
| ChatGPT | AI-assisted software development |

## Installation Instructions

### Prerequisites

- Python 3.10 or newer
- Git
- A modern web browser

### Clone the Repository

```bash
git clone https://github.com/bricenq-art/SmartDesk.git
cd SmartDesk
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

### Activate the Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Start the Application

```bash
python app.py
```

Open the following address in a web browser:

http://127.0.0.1:5000

The SQLite database will be initialized automatically.

## Usage Guide

1. Open the SmartDesk dashboard.
2. Enter a description of a technical problem.
3. Select Analyze Issue.
4. Review the identified category, priority, match score, and troubleshooting recommendations.
5. Select Create Support Ticket to save the issue.
6. Navigate to the Tickets page to manage existing support requests.
7. Search, filter, or update ticket statuses as needed.

## How the AI System Works

SmartDesk uses TF-IDF vectorization and cosine similarity to compare user-submitted technical issue descriptions against a predefined troubleshooting knowledge base.

The system identifies the most relevant knowledge base entry and returns its associated category, priority level, and troubleshooting recommendations.

When no sufficiently relevant match is identified, the application provides general support recommendations.

The displayed match score represents text similarity rather than diagnostic certainty. SmartDesk does not require an external generative AI API or paid subscription.

## Project Structure

```text
SmartDesk/
├── app.py
├── database.py
├── troubleshooting.py
├── requirements.txt
├── requirements.md
├── README.md
├── .gitignore
├── data/
│   └── knowledge_base.json
├── templates/
│   ├── index.html
│   └── tickets.html
├── static/
│   └── style.css
├── tests/
│   ├── test_app.py
│   ├── test_database.py
│   └── test_troubleshooting.py
├── docs/
│   ├── project_planning.md
│   └── ai_usage_log.md
└── screenshots/
```

## Testing

SmartDesk includes 35 automated tests covering:

- Technical issue classification
- Priority assignment
- Input validation
- Fallback recommendations
- Database operations
- Ticket creation
- Ticket status updates
- Search and filtering
- Flask application routes

Run the automated test suite using:

```bash
python -m pytest -v
```

### Final Testing Results

| Test Category | Passed | Failed |
|---|---:|---:|
| Flask Application | 11 | 0 |
| SQLite Database | 6 | 0 |
| AI Troubleshooting Engine | 18 | 0 |
| Total | 35 | 0 |

All 35 automated tests passed successfully with an execution time of 1.66 seconds. The results verified the application's core functionality, database operations, technical issue classification, input validation, and error handling.


## Screenshots

### Troubleshooting Dashboard

![SmartDesk Dashboard](screenshots/dashboard.PNG)

### AI Troubleshooting Recommendations

![Troubleshooting Results](screenshots/Troubleshooting.PNG)

![Additional Troubleshooting Results](screenshots/troubleshooting2.PNG)

### Support Ticket Management

![Ticket Management](screenshots/tickets.PNG)

### Command-Line Troubleshooting Engine

![Engine Testing](screenshots/engine_testing.png)

### Automated Testing

All 35 automated tests passed successfully in 1.66 seconds.

![Automated Testing](screenshots/automated_testing.png)


## Project Documentation

- [Project Planning Document](docs/project_planning.md)
- [Software Requirements Specification](requirements.md)
- [AI Usage Log](docs/ai_usage_log.md)

## Limitations

SmartDesk is designed for local educational and demonstration purposes. Troubleshooting recommendations are limited to the existing knowledge base and may not accurately identify every technical problem.

The application does not currently include user authentication or enterprise-level security features.

## Future Enhancements

- Expanded troubleshooting knowledge base
- Improved natural language processing accuracy
- User authentication and role-based access
- Ticket assignment to IT technicians
- Email notifications
- Ticket analytics and reporting
- Optional generative AI integration
- Cloud deployment

## AI-Assisted Development

ChatGPT was used throughout the software development lifecycle to assist with project planning, requirements analysis, software design, implementation, testing, debugging, and documentation.

AI interactions and student implementation activities are documented in the AI Usage Log.

## Author

Bricen Quebedeaux

Computer Science – Lamar University

[GitHub Profile](https://github.com/bricenq-art)
