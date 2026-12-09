import argparse
import sys
from src.converter import convert_file
from src.errors import ConfigError
def build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Транслятор учебного конфигурационного языка, вариант 10."
    )
    parser.add_argument("input", help="Путь к исходному файлу")
    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Путь к выходному JSON-файлу",
    )
    return parser
def report_error(error: Exception) -> int:
    print(f"Ошибка: {error}", file=sys.stderr)
    return 1
def main(argv: list[str] | None = None) -> int:
    parser = build_argument_parser()
    arguments = parser.parse_args(argv)
    try:
        convert_file(arguments.input, arguments.output)
    except (OSError, ConfigError) as error:
        return report_error(error)
    print(f"JSON сохранен: {arguments.output}")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())