import unittest
from src.errors import ConfigSemanticError
from src.evaluator import evaluate_program
from src.parser import parse_text
class EvaluatorTests(unittest.TestCase):
    pass
    def test_constant_reference(self) -> None:
        source = "var Port 8080.0; table([ ApiPort = ^(Port) ])"
        result = evaluate_program(parse_text(source))
        self.assertEqual(result["ApiPort"], 8080.0)
    def test_multiple_constants(self) -> None:
        source = (
            "var First 1.0; var Second ^(First); "
            "table([ A = ^(First), B = ^(Second) ])"
        )
        result = evaluate_program(parse_text(source))
        self.assertEqual(result, {"A": 1.0, "B": 1.0})
    def test_reference_to_previous_constant(self) -> None:
        source = "var Base 10.0; var Copy ^(Base); table([ X = ^(Copy) ])"
        result = evaluate_program(parse_text(source))
        self.assertEqual(result["X"], 10.0)
    def test_reference_inside_nested_dictionary(self) -> None:
        source = "var Port 443.0; table([ Net = table([ Port = ^(Port) ]) ])"
        result = evaluate_program(parse_text(source))
        self.assertEqual(result["Net"]["Port"], 443.0)
    def test_undefined_constant(self) -> None:
        source = "table([ Port = ^(Unknown) ])"
        with self.assertRaises(ConfigSemanticError):
            evaluate_program(parse_text(source))
    def test_duplicate_constant(self) -> None:
        source = "var Port 80.0; var Port 81.0; table([ X = 1.0 ])"
        with self.assertRaises(ConfigSemanticError):
            evaluate_program(parse_text(source))
    def test_dictionary_constant(self) -> None:
        source = (
            "var Network table([ Port = 443.0 ]); "
            "table([ Server = ^(Network) ])"
        )
        result = evaluate_program(parse_text(source))
        self.assertEqual(result["Server"]["Port"], 443.0)
if __name__ == "__main__":
    unittest.main()