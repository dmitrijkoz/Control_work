import json
import unittest
from pathlib import Path
from src.converter import convert_file
ROOT = Path(__file__).resolve().parents[1]
class ExampleTests(unittest.TestCase):
    pass
    def test_network_configuration(self) -> None:
        result = self.load_example("network_config.uc")
        self.assertEqual(result["Server"]["Port"], 8080.0)
    def test_retail_configuration(self) -> None:
        result = self.load_example("retail_config.uc")
        self.assertEqual(result["Pricing"]["VatPercent"], 20.0)
    @staticmethod
    def load_example(filename: str) -> dict:
        source = ROOT / "examples" / filename
        target = ROOT / "build" / f"{source.stem}.json"
        convert_file(str(source), str(target))
        return json.loads(target.read_text(encoding="utf-8"))
if __name__ == "__main__":
    unittest.main()