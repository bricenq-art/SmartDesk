
import pytest

import database


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    database_path = tmp_path / "test_smartdesk.db"

    monkeypatch.setattr(
        database,
        "DATABASE_PATH",
        database_path
    )

    database.init_db()


def test_empty_database(test_database):
    assert len(database.get_tickets()) == 0


def test_create_ticket(test_database):
    ticket_id = database.create_ticket(
        "My computer is running slow",
        "Performance",
        "Medium",
        "Check Task Manager."
    )

    tickets = database.get_tickets()

    assert ticket_id == 1
    assert len(tickets) == 1
    assert tickets[0]["category"] == "Performance"
    assert tickets[0]["status"] == "Open"


def test_update_ticket_status(test_database):
    ticket_id = database.create_ticket(
        "Printer offline",
        "Printing",
        "Low",
        "Check printer connection."
    )

    updated = database.update_ticket_status(
        ticket_id,
        "Resolved"
    )

    assert updated is True
    assert database.get_tickets()[0]["status"] == "Resolved"


def test_invalid_status(test_database):
    with pytest.raises(ValueError):
        database.update_ticket_status(1, "Invalid")


def test_missing_ticket(test_database):
    assert database.update_ticket_status(
        999,
        "Resolved"
    ) is False


def test_multiple_tickets(test_database):
    for number in range(3):
        database.create_ticket(
            f"Technical issue {number}",
            "General Support",
            "Medium",
            "Contact IT support."
        )

    assert len(database.get_tickets()) == 3
