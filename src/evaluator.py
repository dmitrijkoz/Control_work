from typing import Any
from src.errors import ConfigSemanticError
from src.models import Program, Reference
def resolve_reference(
    reference: Reference,
    constants: dict[str, Any],
) -> Any:
    try:
        return constants[reference.name]
    except KeyError as error:
        message = f"Неизвестная константа: {reference.name}"
        raise ConfigSemanticError(message) from error
def evaluate_dictionary(
    value: dict[str, Any],
    constants: dict[str, Any],
) -> dict[str, Any]:
    return {
        name: evaluate_value(item, constants)
        for name, item in value.items()
    }
def evaluate_value(value: Any, constants: dict[str, Any]) -> Any:
    if isinstance(value, Reference):
        return resolve_reference(value, constants)
    if isinstance(value, dict):
        return evaluate_dictionary(value, constants)
    return value
def evaluate_program(program: Program) -> Any:
    constants: dict[str, Any] = {}
    for declaration in program.declarations:
        if declaration.name in constants:
            message = f"Константа объявлена повторно: {declaration.name}"
            raise ConfigSemanticError(message)
        constants[declaration.name] = evaluate_value(
            declaration.value,
            constants,
        )
    return evaluate_value(program.value, constants)