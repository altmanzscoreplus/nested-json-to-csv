import json
from json_to_csv import flatten_json_iterative, json_to_csv_rows

def test_flatten_simple_object():
    data = {"a": 1, "b": {"c": 2}}
    flat = flatten_json_iterative(data)
    assert flat == {"a": 1, "b.c": 2}


def test_flatten_list():
    data = {"items": [1, 2, {"x": 3}]}
    flat = flatten_json_iterative(data)
    assert flat["items[0]"] == 1
    assert flat["items[1]"] == 2
    assert flat["items[2].x"] == 3


def test_json_to_csv_rows_list():
    data = [
        {"id": 1, "name": "Alice"},
        {"id": 2, "details": {"name": "Bob"}}
    ]
    rows = json_to_csv_rows(data)
    assert len(rows) == 2
    assert rows[0]["id"] == 1
    assert rows[0]["name"] == "Alice"
    assert rows[1]["id"] == 2
    assert rows[1]["details.name"] == "Bob"
