# JSON to CSV Converter (Infinite Depth)
### Developed by Business Compass LLC

This repository provides a Python package and CLI tool that converts **arbitrarily
nested JSON** (any depth) into a **flat CSV** using a **stack-based, non-recursive
algorithm**.

---

## 🚀 Features

- Handles **infinite nesting depth** (limited only by memory)
- Iterative (no recursion) → safe for very deep JSON
- Flattens:
  - Objects → `user.address.street`
  - Arrays → `items[0].name`
- Accepts:
  - A single JSON object
  - An array of JSON objects
- Outputs consistent, sorted CSV columns

---

## 📦 Installation

Clone the repo:

```bash
git clone https://github.com/<your-org-or-user>/json-to-csv.git
cd json-to-csv
```

(Optional) Install in editable mode:

```bash
pip install -e .
```

This installs the `json-to-csv` CLI command.

---

## 🧪 Usage

### CLI (recommended)

```bash
# From installed package
json-to-csv input.json output.csv

# Or read JSON from stdin and write CSV to stdout
cat input.json | json-to-csv - > output.csv
```

### Direct script

```bash
python json_to_csv.py input.json output.csv
```

- `input.json` – path to your JSON file (use `-` to read from stdin)
- `output.csv` – optional path to output CSV (defaults to stdout)

---

## 🛠 Example

**Input JSON (`examples/sample.json`)**

```json
{
  "user": {
    "name": "John",
    "age": 30,
    "contacts": [
      { "type": "phone", "value": "123" },
      { "type": "email", "value": "john@example.com" }
    ]
  }
}
```

**Command**

```bash
json-to-csv examples/sample.json output.csv
```

**Output CSV (conceptual)**

| user.name | user.age | user.contacts[0].type | user.contacts[0].value | user.contacts[1].type | user.contacts[1].value |
|-----------|----------|------------------------|------------------------|------------------------|------------------------|
| John      | 30       | phone                  | 123                    | email                  | john@example.com       |

---

## 🧬 Library Usage

You can also use this as a library:

```python
from json_to_csv import flatten_json_iterative, json_to_csv_rows, write_csv

data = {
    "user": {
        "name": "Jane",
        "tags": ["admin", "editor"]
    }
}

row = flatten_json_iterative(data)
print(row)
# {'user.name': 'Jane', 'user.tags[0]': 'admin', 'user.tags[1]': 'editor'}
```

---

## 🧪 Running Tests

This project uses `pytest`.

```bash
pip install -e .[dev]
pytest
```

---

## 📄 License

This project is licensed under the MIT License.

© 2025 Business Compass LLC.

See the [LICENSE](LICENSE) file for full details.

---

## ⚠️ No Warranty

This software is provided **“AS IS”**, without any kind of warranty, guarantee,
or promise of fitness for any purpose. Business Compass LLC and the contributors
are **not liable** for any damages, data loss, or business interruption arising
from the use of this software.

Use at your own risk.
