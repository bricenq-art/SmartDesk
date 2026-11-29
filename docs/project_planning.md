# SmartDesk – Project Planning Document

## 1. Problem Statement

Individuals and organizations frequently encounter computer-related problems that require technical support. Many of these problems are common and can be resolved through basic troubleshooting without requiring immediate assistance from an IT technician.

SmartDesk aims to address this problem by providing an AI-assisted help desk application that analyzes technical issues, recommends troubleshooting steps, and allows users to create and manage support tickets.

## 2. Project Objectives

- Develop a functional web-based IT support application.
- Utilize machine learning to identify common technical problems.
- Provide relevant troubleshooting recommendations.
- Implement a support ticket management system.
- Demonstrate AI-assisted software development throughout the project.
- Maintain professional documentation and version control.

## 3. Functional Requirements

- Accept descriptions of technical problems.
- Automatically classify technical issues.
- Recommend troubleshooting instructions.
- Assign priority levels to support requests.
- Create and store support tickets.
- Display and search existing support tickets.
- Allow users to update ticket statuses.
- Validate user input and handle errors.

## 4. System Features

### AI Troubleshooting Assistant

Uses natural language processing and similarity matching to compare user descriptions against a predefined IT troubleshooting knowledge base.

### Ticket Management

Allows users to create, view, search, and update support tickets.

### Dashboard

Provides an accessible interface for submitting technical issues and viewing troubleshooting recommendations.

### Database Management

Stores support ticket information locally using SQLite.

## 5. Software Design

SmartDesk will follow a modular web application architecture consisting of a presentation layer, application layer, troubleshooting engine, and database layer.

The presentation layer will provide the user interface. Flask will process requests and coordinate communication between the interface, troubleshooting engine, and database.

The troubleshooting engine will use TF-IDF vectorization and cosine similarity to identify relevant solutions from a predefined knowledge base.

## 6. Technology Stack

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- SQLite
- Scikit-learn
- Pytest
- Git and GitHub
- ChatGPT

## 7. Development Timeline

| Date | Development Activity |
|---|---|
| November 28, 2026 | Project planning and requirements analysis |
| November 28, 2026 | Repository and application initialization |
| November 28, 2026 | Database and troubleshooting engine development |
| November 28–29, 2026 | Frontend and ticket management development |
| November 29, 2026 | Testing and debugging |
| November 29, 2026 | Documentation, screenshots, and final submission |

## 8. Expected Outcome

The final application will provide a functional IT help desk platform capable of analyzing common technical issues, recommending troubleshooting procedures, and managing support tickets. The project will demonstrate practical software engineering principles and the effective use of AI-assisted development tools.
