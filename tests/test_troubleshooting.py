
import pytest

from troubleshooting import TroubleshootingEngine


@pytest.fixture(scope="module")
def engine():
    return TroubleshootingEngine()


@pytest.mark.parametrize("description, expected_category", [
    ("My WiFi is not connecting", "Networking"),
    ("My computer is running slow", "Performance"),
    ("I forgot my password", "Account Access"),
    ("My printer is offline", "Printing"),
    ("I received a phishing email", "Cybersecurity"),
    ("My monitor has a black screen", "Display"),
    ("My headphones have no sound", "Audio"),
    ("My SSD storage is full", "Storage"),
    ("My application keeps crashing", "Software"),
    ("My laptop has no power", "Hardware")
])
def test_issue_classification(engine, description, expected_category):
    result = engine.analyze(description)
    assert result["category"] == expected_category
    assert len(result["steps"]) > 0


def test_unknown_issue(engine):
    result = engine.analyze("banana")
    assert result["category"] == "General Support"


@pytest.mark.parametrize("description", [
    "",
    "   ",
    "abc",
    None,
    "a" * 2001
])
def test_invalid_input(engine, description):
    with pytest.raises(ValueError):
        engine.analyze(description)


def test_priority_assignment(engine):
    result = engine.analyze("My computer has ransomware")
    assert result["priority"] == "High"


def test_similarity_score(engine):
    result = engine.analyze("My printer is offline")
    assert 0 <= result["confidence"] <= 100
