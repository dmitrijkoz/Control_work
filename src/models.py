from dataclasses import dataclass
from typing import Any
@dataclass(frozen=True)
class Reference:
    name: str
@dataclass(frozen=True)
class Declaration:
    name: str
    value: Any
@dataclass(frozen=True)
class Program:
    declarations: list[Declaration]
    value: Any