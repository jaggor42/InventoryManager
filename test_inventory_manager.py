import pytest
from inventory_manager import (
    load_inventory,
    save_inventory,
    find_matching_items
)


@pytest.fixture
def sample_inventory():
    return [
        {"name": "USB-C Cable", "category": "Electronics", "quantity": 12},
        {"name": "HDMI Cable", "category": "Electronics", "quantity": 6},
        {"name": "Notebook", "category": "Classroom Supplies", "quantity": 3},
        {"name": "Printer Paper", "category": "Office Supplies", "quantity": 25}
    ]


def test_load_valid_inventory(tmp_path):
    # Arrange
    file = tmp_path / "inventory.txt"
    file.write_text("Notebook|Classroom Supplies|3\n\n")

    # Act
    result = load_inventory(file)

    # Assert
    assert result == [
        {"name": "Notebook", "category": "Classroom Supplies", "quantity": 3}
    ]
    assert isinstance(result[0]["quantity"], int)


def test_load_missing_file(tmp_path):
    file = tmp_path / "missing.txt"

    result = load_inventory(file)

    assert result == []


def test_save_inventory(tmp_path, sample_inventory):
    file = tmp_path / "inventory.txt"

    save_inventory(sample_inventory, file)

    assert file.read_text().splitlines() == [
        "USB-C Cable|Electronics|12",
        "HDMI Cable|Electronics|6",
        "Notebook|Classroom Supplies|3",
        "Printer Paper|Office Supplies|25"
    ]


def test_save_empty_inventory(tmp_path):
    file = tmp_path / "inventory.txt"

    save_inventory([], file)

    assert file.read_text() == ""


def test_save_load_round_trip(tmp_path, sample_inventory):
    file = tmp_path / "inventory.txt"

    save_inventory(sample_inventory, file)
    result = load_inventory(file)

    assert result == sample_inventory


@pytest.mark.parametrize(
    "term, expected",
    [
        ("Notebook", ["Notebook"]),
        ("Printer", ["Printer Paper"]),
        ("NOTEBOOK", ["Notebook"]),
        ("Cable", ["USB-C Cable", "HDMI Cable"]),
        ("Keyboard", []),
        ("", []),
        ("   ", [])
    ],
    ids=[
        "exact-match",
        "partial-match",
        "case-insensitive",
        "multiple-matches",
        "no-matches",
        "empty-search",
        "whitespace-search"
    ]
)
def test_search_inventory(sample_inventory, term, expected):
    result = find_matching_items(sample_inventory, term)

    assert [item["name"] for item in result] == expected