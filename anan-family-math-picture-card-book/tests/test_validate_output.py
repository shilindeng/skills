import copy
import importlib.util
import json
import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = SKILL_ROOT / "scripts" / "validate_output.py"
EXAMPLE_PATH = SKILL_ROOT / "examples" / "output_example.json"

spec = importlib.util.spec_from_file_location("validate_output", VALIDATOR_PATH)
validate_output = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(validate_output)


def load_example():
    with EXAMPLE_PATH.open("r", encoding="utf-8-sig") as file:
        return json.load(file)


class ValidateOutputTest(unittest.TestCase):
    def test_example_output_passes_validation(self):
        errors = validate_output.validate_data(load_example())
        self.assertEqual(errors, [])

    def test_missing_title_fails(self):
        data = load_example()
        data.pop("title")
        errors = validate_output.validate_data(data)
        self.assertTrue(any("title" in error for error in errors))

    def test_empty_math_cards_fails(self):
        data = load_example()
        data["math_cards"] = []
        errors = validate_output.validate_data(data)
        self.assertTrue(any("math_cards" in error for error in errors))

    def test_illustration_only_missing_image_prompt_fails(self):
        data = copy.deepcopy(load_example())
        data["image_generation_mode"] = "illustration_only"
        data["math_cards"][0].pop("image_prompt")
        errors = validate_output.validate_data(data)
        self.assertTrue(any("image_prompt" in error for error in errors))

    def test_final_card_missing_front_prompt_fails(self):
        data = copy.deepcopy(load_example())
        data["math_cards"][0].pop("final_front_image_prompt")
        errors = validate_output.validate_data(data)
        self.assertTrue(any("final_front_image_prompt" in error for error in errors))

    def test_final_card_missing_front_title_text_fails(self):
        data = copy.deepcopy(load_example())
        data["math_cards"][0]["front_card_text"].pop("title_text")
        errors = validate_output.validate_data(data)
        self.assertTrue(any("title_text" in error for error in errors))

    def test_front_and_back_missing_back_prompt_fails(self):
        data = copy.deepcopy(load_example())
        data["math_cards"][0].pop("final_back_image_prompt")
        errors = validate_output.validate_data(data)
        self.assertTrue(any("final_back_image_prompt" in error for error in errors))

    def test_card_missing_image_asset_fails(self):
        data = copy.deepcopy(load_example())
        data["math_cards"][0].pop("image_asset")
        errors = validate_output.validate_data(data)
        self.assertTrue(any("image_asset" in error for error in errors))

    def test_card_image_asset_without_pointer_fails(self):
        data = copy.deepcopy(load_example())
        data["math_cards"][0]["image_asset"] = {
            "status": "generated",
            "source": "codex_app",
            "asset_ref": "",
            "asset_path": "",
            "asset_url": "",
        }
        errors = validate_output.validate_data(data)
        self.assertTrue(any("asset_ref" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
