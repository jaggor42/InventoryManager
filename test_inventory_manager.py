import pytest
from inventory_manager import (
    load_inventory,
    save_inventory,
    find_matching_items,
    remove_item_by_number,
    update_item_quantity,
    validate_new_item,
    calculate_summary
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


@pytest.mark.parametrize(
    "item_number",
    [1, 2, 4],
    ids=["first-item", "middle-item", "last-item"]
)
def test_remove_valid_item(sample_inventory, item_number):
    # Arrange
    expected = sample_inventory.copy()
    expected_removed = expected.pop(item_number - 1)

    # Act
    removed = remove_item_by_number(sample_inventory, item_number)

    # Assert
    assert removed == expected_removed
    assert sample_inventory == expected


@pytest.mark.parametrize(
    "item_number",
    [0, -1, 5],
    ids=["zero", "negative", "out-of-range"]
)
def test_remove_invalid_item(sample_inventory, item_number):
    original = sample_inventory.copy()

    result = remove_item_by_number(sample_inventory, item_number)

    assert result is None
    assert sample_inventory == original


@pytest.mark.parametrize(
    "quantity",
    [10, 0],
    ids=["valid-quantity", "zero-quantity"]
)
def test_update_valid_quantity(sample_inventory, quantity):
    expected = [item.copy() for item in sample_inventory]
    expected[0]["quantity"] = quantity

    result = update_item_quantity(sample_inventory, 1, quantity)

    assert result is True
    assert sample_inventory == expected


@pytest.mark.parametrize(
    "item_number, quantity",
    [(0, 10), (-1, 10), (5, 10), (1, -1)],
    ids=["zero-index", "negative-index", "out-of-range", "negative-quantity"]
)
def test_update_invalid_quantity(sample_inventory, item_number, quantity):
    original = [item.copy() for item in sample_inventory]

    result = update_item_quantity(
        sample_inventory, item_number, quantity
    )

    assert result is False
    assert sample_inventory == original

@pytest.mark.parametrize(
    "name, category, quantity, expected",
    [
        ("Keyboard", "Electronics", 10, None),
        ("", "Electronics", 10, "Invalid item name."),
        ("Keyboard", "", 10, "Invalid category."),
        ("Key|board", "Electronics", 10, "Invalid item name."),
        ("Keyboard", "Elec|tronics", 10, "Invalid category."),
        ("Keyboard", "Electronics", -1,
         "Quantity must be a nonnegative whole number."),
        ("Notebook", "Electronics", 10,
         "An item with this name already exists."),
        ("NOTEBOOK", "Electronics", 10,
         "An item with this name already exists."),
        ("Keyboard", "Electronics", "abc",
         "Quantity must be a nonnegative whole number."),
        ("Keyboard", "Electronics", 0, None)
    ],
    ids=[
        "valid-item",
        "empty-name",
        "empty-category",
        "invalid-name-character",
        "invalid-category-character",
        "negative-quantity",
        "duplicate-name",
        "case-insensitive-duplicate",
        "nonnumeric-quantity",
        "zero-quantity"
    ]
)
def test_validate_new_item(
    sample_inventory, name, category, quantity, expected
):
    # Arrange
    inventory = sample_inventory

    # Act
    result = validate_new_item(
        inventory, name, category, quantity
    )

    # Assert
    assert result == expected

def test_inventory_summary(sample_inventory):
    # Arrange
    inventory = sample_inventory

    # Act
    result = calculate_summary(inventory)

    # Assert
    assert result["total_items"] == 4
    assert result["total_quantity"] == 46
    assert result["low_stock"] == 1
    assert result["category_counts"] == {
        "electronics": 2,
        "classroom supplies": 1,
        "office supplies": 1
    }


def test_empty_inventory_summary():
    inventory = []

    result = calculate_summary(inventory)

    assert result == {
        "total_items": 0,
        "total_quantity": 0,
        "low_stock": 0,
        "category_counts": {}
    }


def test_category_counts_ignore_capitalization(sample_inventory):
    sample_inventory[1]["category"] = "ELECTRONICS"

    result = calculate_summary(sample_inventory)

    assert result["category_counts"]["electronics"] == 2
    assert len(result["category_counts"]) == 3


@pytest.mark.parametrize(
    "quantity, expected",
    [(4, 1), (5, 0)],
    ids=["below-low-stock-boundary", "at-low-stock-boundary"]
)
def test_low_stock_boundary(quantity, expected):
    inventory = [
        {
            "name": "Notebook",
            "category": "Supplies",
            "quantity": quantity
        }
    ]

    result = calculate_summary(inventory)

    assert result["low_stock"] == expected