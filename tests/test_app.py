
import pytest

import database
from app import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DATABASE_PATH",
        tmp_path / "test_app.db"
    )

    database.init_db()

    monkeypatch.setitem(app.config, "TESTING", True)

    with app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"SmartDesk" in response.data


def test_analyze_issue(client):
    response = client.post("/", data={
        "description": "My printer is offline"
    })

    assert response.status_code == 200
    assert b"Printing" in response.data
    assert b"Recommended Solution" in response.data


def test_invalid_description(client):
    response = client.post("/", data={
        "description": "abc"
    })

    assert b"Please enter at least 5 characters" in response.data


def test_create_ticket(client):
    response = client.post("/create-ticket", data={
        "description": "My computer is running slow"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Support ticket created successfully" in response.data
    assert len(database.get_tickets()) == 1


def test_invalid_ticket(client):
    response = client.post("/create-ticket", data={
        "description": ""
    })

    assert response.status_code == 400


def test_ticket_page(client):
    response = client.get("/tickets")

    assert response.status_code == 200
    assert b"Support Tickets" in response.data


def test_update_status(client):
    ticket_id = database.create_ticket(
        "Printer offline",
        "Printing",
        "Low",
        "Check connection."
    )

    response = client.post(
        f"/tickets/{ticket_id}/status",
        data={"status": "Resolved"},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert database.get_tickets()[0]["status"] == "Resolved"


def test_ticket_search(client):
    database.create_ticket(
        "Printer offline",
        "Printing",
        "Low",
        "Check connection."
    )

    database.create_ticket(
        "Computer running slow",
        "Performance",
        "Medium",
        "Check Task Manager."
    )

    response = client.get("/tickets?search=printer")

    assert b"Printer offline" in response.data
    assert b"Computer running slow" not in response.data


def test_status_filter(client):
    ticket_id = database.create_ticket(
        "Printer offline",
        "Printing",
        "Low",
        "Check connection."
    )

    database.update_ticket_status(ticket_id, "Resolved")

    response = client.get("/tickets?status=Open")

    assert b"No tickets found" in response.data


def test_invalid_status(client):
    response = client.post(
        "/tickets/1/status",
        data={"status": "Invalid"}
    )

    assert response.status_code == 400


def test_missing_ticket(client):
    response = client.post(
        "/tickets/999/status",
        data={"status": "Resolved"}
    )

    assert response.status_code == 404
