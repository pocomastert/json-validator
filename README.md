# json-validator

Lightweight JSON schema validator for Python.

## Installation

```bash
pip install json-validator
```

## Usage

```python
from json_validator import validate_json

schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "number", "minimum": 0}
    },
    "required": ["name"]
}

data = {"name": "Alice", "age": 30}
validate_json(data, schema)
```
