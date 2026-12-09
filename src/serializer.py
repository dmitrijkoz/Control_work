import json
from typing import Any
def to_json(value: Any) -> str:
    return json.dumps(
        value,
        ensure_ascii=False,
        indent=4,
        allow_nan=False,
    ) + "\n"