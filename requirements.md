# SmartDesk – Software Requirements Specification

## 1. Project Overview

SmartDesk is an AI-assisted IT help desk application designed to provide automated troubleshooting recommendations and support ticket management.

## 2. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | The system shall accept user descriptions of technical issues. |
| FR-02 | The system shall classify issues using natural language processing. |
| FR-03 | The system shall provide relevant troubleshooting recommendations. |
| FR-04 | The system shall assign a recommended priority level. |
| FR-05 | The system shall allow users to create support tickets. |
| FR-06 | The system shall store tickets in a SQLite database. |
| FR-07 | The system shall display existing support tickets. |
| FR-08 | The system shall allow users to search and filter tickets. |
| FR-09 | The system shall allow users to update ticket statuses. |
| FR-10 | The system shall validate input and display appropriate error messages. |
| FR-11 | The system shall provide general guidance when no relevant solution is found. |

## 3. Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR-01 | The application shall provide a user-friendly interface. |
| NFR-02 | The application should process typical requests within five seconds. |
| NFR-03 | The source code shall follow consistent coding conventions. |
| NFR-04 | The application shall use a modular and maintainable design. |
| NFR-05 | The application shall handle invalid input without crashing. |
| NFR-06 | Database queries shall use parameterized statements. |
| NFR-07 | The application shall operate without requiring a paid external AI service. |
| NFR-08 | Core application functionality shall be covered by automated tests. |

## 4. Assumptions

- Users have access to a modern web browser.
- Python and required dependencies are installed.
- The application is initially intended for local operation.
- Troubleshooting recommendations are based on a predefined knowledge base.
- Users are responsible for following troubleshooting instructions appropriately.

## 5. Project Scope

### Included

- Automated technical issue classification.
- Troubleshooting recommendations.
- Priority assignment.
- Support ticket creation and management.
- Ticket search and filtering.
- Local database storage.
- Input validation and error handling.
- Automated software testing.

### Excluded

- User authentication.
- Remote computer management.
- Enterprise network integration.
- Email notifications.
- Cloud deployment.
- External generative AI API integration.

## 6. Acceptance Criteria

The project will be considered complete when users can submit technical issues, receive relevant troubleshooting recommendations, create support tickets, search existing tickets, and update ticket statuses through a working web interface. Core functionality must be tested and documented.
