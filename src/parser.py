from pathlib import Path
from typing import Any
from lark import Lark, Transformer
from lark.exceptions import UnexpectedInput
from src.errors import ConfigSyntaxError
from src.models import Declaration, Program, Reference
GRAMMAR_PATH = Path(__file__).with_name("grammar.lark")
GRAMMAR = GRAMMAR_PATH.read_text(encoding="utf-8")
PARSER = Lark(GRAMMAR, parser="lalr", start="start")
class ConfigTransformer(Transformer):
    pass
    def number(self, items: list[Any]) -> float:
        return float(items[0])
    def reference(self, items: list[Any]) -> Reference:
        return Reference(str(items[0]))
    def pair(self, items: list[Any]) -> tuple[str, Any]:
        return str(items[0]), items[1]
    def dictionary(self, items: list[Any]) -> dict[str, Any]:
        result = {}
        for pair in items:
            if pair is None:
                continue
            name, value = pair
            if name in result:
                raise ConfigSyntaxError(
                    f"Повторяющийся ключ словаря: {name}"
                )
            result[name] = value
        return result
    def declaration(self, items: list[Any]) -> Declaration:
        return Declaration(str(items[0]), items[1])
    def start(self, items: list[Any]) -> Program:
        return Program(list(items[:-1]), items[-1])
def format_syntax_error(error: UnexpectedInput, source: str) -> str:
    location = f"строка {error.line}, столбец {error.column}"
    context = error.get_context(source, span=35).strip()
    return f"Синтаксическая ошибка ({location}).\n{context}"
def parse_text(source: str) -> Program:
    try:
        tree = PARSER.parse(source)
        return ConfigTransformer().transform(tree)
    except UnexpectedInput as error:
        message = format_syntax_error(error, source)
        raise ConfigSyntaxError(message) from error
    except ConfigSyntaxError:
        raise
    except Exception as error:
        cause = getattr(error, "orig_exc", error)
        if isinstance(cause, ConfigSyntaxError):
            raise cause from error
        raise ConfigSyntaxError(str(cause)) from error