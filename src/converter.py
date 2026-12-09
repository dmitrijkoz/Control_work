from pathlib import Path
from typing import Any
from src.evaluator import evaluate_program
from src.parser import parse_text
from src.serializer import to_json
def convert_text(source: str) -> str:
    program = parse_text(source)
    result = evaluate_program(program)
    return to_json(result)
def convert_file(input_path: str, output_path: str) -> None:
    source = Path(input_path).read_text(encoding="utf-8")
    output = convert_text(source)
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(output, encoding="utf-8")