import json
import tempfile
import unittest
from pathlib import Path
from src.converter import convert_file, convert_text
class ConverterTests(unittest.TestCase):
    pass
    def test_json_output(self) -> None:
        result = convert_text("table([ Port = 80.0 ])")
        self.assertEqual(json.loads(result), {"Port": 80.0})
    def test_nested_json_output(self) -> None:
        source = "table([ Net = table([ Port = 443.0 ]) ])"
        result = json.loads(convert_text(source))
        self.assertEqual(result["Net"]["Port"], 443.0)
    def test_constant_is_resolved_in_json(self) -> None:
        source = "var Port 443.0; table([ ApiPort = ^(Port) ])"
        result = json.loads(convert_text(source))
        self.assertEqual(result["ApiPort"], 443.0)
    def test_file_conversion(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            input_file, output_file = self.file_paths(directory)
            input_file.write_text(
                "table([ Port = 80.0 ])",
                encoding="utf-8",
            )
            convert_file(str(input_file), str(output_file))
            data = json.loads(output_file.read_text(encoding="utf-8"))
        self.assertEqual(data["Port"], 80.0)
    def test_output_parent_is_created(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            input_file, output_file = self.file_paths(directory)
            input_file.write_text("table([ X = 1.0 ])", encoding="utf-8")
            output_file = Path(directory) / "nested" / "result.json"
            convert_file(str(input_file), str(output_file))
            self.assertTrue(output_file.exists())
    @staticmethod
    def file_paths(directory: str) -> tuple[Path, Path]:
        base = Path(directory)
        return base / "input.uc", base / "result.json"
if __name__ == "__main__":
    unittest.main()