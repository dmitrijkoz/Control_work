import unittest
from src.errors import ConfigSyntaxError
from src.parser import parse_text
class ParserTests(unittest.TestCase):
    pass
    def test_decimal_number(self) -> None:
        program = parse_text("12.75")
        self.assertEqual(program.value, 12.75)
    def test_decimal_without_integer_part(self) -> None:
        program = parse_text(".625")
        self.assertEqual(program.value, 0.625)
    def test_empty_dictionary(self) -> None:
        program = parse_text("table([ ])")
        self.assertEqual(program.value, {})
    def test_dictionary_with_one_number(self) -> None:
        program = parse_text("table([ Port = 8080.0 ])")
        self.assertEqual(program.value, {"Port": 8080.0})
    def test_dictionary_with_several_fields(self) -> None:
        source = "table([ First = 1.0, Second = 2.0 ])"
        program = parse_text(source)
        self.assertEqual(len(program.value), 2)
    def test_dictionary_with_trailing_comma(self) -> None:
        program = parse_text("table([ Port = 80.0, ])")
        self.assertEqual(program.value["Port"], 80.0)
    def test_nested_dictionary(self) -> None:
        source = "table([ Server = table([ Port = 80.0 ]) ])"
        program = parse_text(source)
        self.assertEqual(program.value["Server"]["Port"], 80.0)
    def test_uppercase_name(self) -> None:
        parse_text("table([ Server1 = 1.0 ])")
    def test_underscore_name(self) -> None:
        parse_text("table([ _Server = 1.0 ])")
    def test_constant_declaration(self) -> None:
        program = parse_text("var Port 80.0; table([ X = 1.0 ])")
        self.assertEqual(program.declarations[0].name, "Port")
    def test_constant_reference(self) -> None:
        source = "var Port 80.0; table([ X = ^(Port) ])"
        program = parse_text(source)
        self.assertEqual(program.value["X"].name, "Port")
    def test_invalid_integer_number(self) -> None:
        with self.assertRaises(ConfigSyntaxError):
            parse_text("123")
    def test_invalid_lowercase_initial(self) -> None:
        with self.assertRaises(ConfigSyntaxError):
            parse_text("table([ server = 1.0 ])")
    def test_invalid_string(self) -> None:
        with self.assertRaises(ConfigSyntaxError):
            parse_text('table([ Name = "server" ])')
    def test_missing_semicolon(self) -> None:
        with self.assertRaises(ConfigSyntaxError):
            parse_text("var Port 80.0 table([ X = 1.0 ])")
    def test_missing_dictionary_separator(self) -> None:
        source = "table([ First = 1.0 Second = 2.0 ])"
        with self.assertRaises(ConfigSyntaxError):
            parse_text(source)
    def test_duplicate_dictionary_key(self) -> None:
        source = "table([ Port = 80.0, Port = 81.0 ])"
        with self.assertRaises(ConfigSyntaxError):
            parse_text(source)
if __name__ == "__main__":
    unittest.main()