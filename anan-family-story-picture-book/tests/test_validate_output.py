from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_output.py"
MINIMAL_PNG = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000a49444154789c6360000000020001e221bc33000000"
    "0049454e44ae426082"
)

spec = importlib.util.spec_from_file_location("validate_output", SCRIPT)
validate_output = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(validate_output)


def load_example(name: str):
    with (ROOT / "examples" / name).open("r", encoding="utf-8") as file:
        return json.load(file)


def test_single_example_passes():
    data = load_example("output_example_single.json")
    assert validate_output.validate_document(data) == []


def test_batch_example_passes():
    data = load_example("output_example_batch.json")
    assert validate_output.validate_document(data) == []


def test_missing_project_title_fails():
    data = load_example("output_example_single.json")
    data.pop("project_title")
    errors = validate_output.validate_document(data)
    assert any("project_title" in error for error in errors)


def test_empty_story_pages_fails():
    data = load_example("output_example_single.json")
    data["stories"][0]["story_pages"] = []
    errors = validate_output.validate_document(data)
    assert any("story_pages" in error for error in errors)


def test_missing_cover_page_fails():
    data = load_example("output_example_single.json")
    data["stories"][0].pop("cover_page")
    errors = validate_output.validate_document(data)
    assert any("cover_page" in error for error in errors)


def test_missing_family_intro_page_fails():
    data = load_example("output_example_single.json")
    data["stories"][0].pop("family_intro_page")
    errors = validate_output.validate_document(data)
    assert any("family_intro_page" in error for error in errors)


def test_story_outline_page_count_mismatch_fails():
    data = load_example("output_example_single.json")
    data["stories"][0]["story_outline"]["page_count"] = 99
    errors = validate_output.validate_document(data)
    assert any("page_count" in error for error in errors)


def test_missing_required_story_page_field_fails():
    data = load_example("output_example_single.json")
    data["stories"][0]["story_pages"][0].pop("featured_characters")
    errors = validate_output.validate_document(data)
    assert any("featured_characters" in error for error in errors)


def test_missing_virtue_focus_fails():
    data = load_example("output_example_single.json")
    data["stories"][0].pop("virtue_focus")
    errors = validate_output.validate_document(data)
    assert any("virtue_focus" in error for error in errors)


def test_missing_novelty_hook_fails():
    data = load_example("output_example_single.json")
    data["stories"][0]["story_outline"].pop("novelty_hook")
    errors = validate_output.validate_document(data)
    assert any("novelty_hook" in error for error in errors)


def test_missing_family_plot_role_for_featured_member_fails():
    data = load_example("output_example_single.json")
    data["stories"][0]["story_outline"]["family_plot_roles"] = [
        role for role in data["stories"][0]["story_outline"]["family_plot_roles"] if "奶奶" not in role["member"]
    ]
    errors = validate_output.validate_document(data)
    assert any("奶奶素云" in error for error in errors)


def test_missing_lesson_delivery_fails():
    data = load_example("output_example_single.json")
    data["stories"][0]["story_outline"].pop("lesson_delivery")
    errors = validate_output.validate_document(data)
    assert any("lesson_delivery" in error for error in errors)


def test_final_page_image_missing_prompt_fails():
    data = load_example("output_example_single.json")
    data = copy.deepcopy(data)
    data["stories"][0]["story_pages"][0].pop("final_page_image_prompt")
    errors = validate_output.validate_document(data)
    assert any("final_page_image_prompt" in error for error in errors)


def test_batch_missing_batch_summary_fails():
    data = load_example("output_example_batch.json")
    data.pop("batch_summary")
    errors = validate_output.validate_document(data)
    assert any("batch_summary" in error for error in errors)


def test_require_generated_assets_fails_without_image_asset():
    data = load_example("output_example_single.json")
    errors = validate_output.validate_document(data, require_generated_assets=True, base_dir=ROOT / "examples")
    assert any("image_asset" in error for error in errors)


def test_require_generated_assets_fails_without_family_intro_asset(tmp_path):
    image = tmp_path / "page.png"
    image.write_bytes(MINIMAL_PNG)

    data = load_example("output_example_single.json")
    story = data["stories"][0]
    asset = {
        "status": "generated",
        "source": "codex_app",
        "asset_path": str(image),
        "asset_url": "",
        "asset_ref": "",
        "text_in_image": True,
        "generation_prompt": "test prompt",
        "review_notes": "checked",
    }
    story["cover_page"]["image_asset"] = dict(asset)
    story["title_copyright_page"]["image_asset"] = dict(asset)
    story["gift_dedication_page"]["image_asset"] = dict(asset)
    story["ending_page"]["image_asset"] = dict(asset)
    story["back_cover_page"]["image_asset"] = dict(asset)
    for page in story["story_pages"]:
        page["image_asset"] = dict(asset)

    errors = validate_output.validate_document(data, require_generated_assets=True, base_dir=tmp_path)
    assert any("family_intro_page.image_asset" in error for error in errors)


def test_require_generated_assets_passes_with_real_asset(tmp_path):
    image = tmp_path / "page.png"
    image.write_bytes(MINIMAL_PNG)

    data = load_example("output_example_single.json")
    story = data["stories"][0]
    asset = {
        "status": "generated",
        "source": "codex_app",
        "asset_path": str(image),
        "asset_url": "",
        "asset_ref": "",
        "text_in_image": True,
        "generation_prompt": "test prompt",
        "review_notes": "checked",
    }
    story["cover_page"]["image_asset"] = dict(asset)
    story["title_copyright_page"]["image_asset"] = dict(asset)
    story["gift_dedication_page"]["image_asset"] = dict(asset)
    story["family_intro_page"]["image_asset"] = dict(asset)
    story["ending_page"]["image_asset"] = dict(asset)
    story["back_cover_page"]["image_asset"] = dict(asset)
    for page in story["story_pages"]:
        page["image_asset"] = dict(asset)

    errors = validate_output.validate_document(data, require_generated_assets=True, base_dir=tmp_path)
    assert errors == []


def test_require_generated_assets_rejects_non_image_file(tmp_path):
    image = tmp_path / "page.png"
    image.write_bytes(b"not an image")

    data = load_example("output_example_single.json")
    story = data["stories"][0]
    asset = {
        "status": "generated",
        "source": "codex_app",
        "asset_path": str(image),
        "asset_url": "",
        "asset_ref": "",
        "text_in_image": True,
        "generation_prompt": "test prompt",
        "review_notes": "checked",
    }
    story["cover_page"]["image_asset"] = dict(asset)
    story["title_copyright_page"]["image_asset"] = dict(asset)
    story["gift_dedication_page"]["image_asset"] = dict(asset)
    story["family_intro_page"]["image_asset"] = dict(asset)
    story["ending_page"]["image_asset"] = dict(asset)
    story["back_cover_page"]["image_asset"] = dict(asset)
    for page in story["story_pages"]:
        page["image_asset"] = dict(asset)

    errors = validate_output.validate_document(data, require_generated_assets=True, base_dir=tmp_path)
    assert any("not a supported image" in error for error in errors)


def test_require_generated_assets_rejects_local_composited_page(tmp_path):
    image = tmp_path / "page.png"
    image.write_bytes(MINIMAL_PNG)

    data = load_example("output_example_single.json")
    story = data["stories"][0]
    asset = {
        "status": "generated",
        "source": "local_text_compositor",
        "asset_path": str(image),
        "asset_url": "",
        "asset_ref": "",
        "text_in_image": True,
        "generation_prompt": "test prompt",
        "review_notes": "checked",
    }
    story["cover_page"]["image_asset"] = dict(asset)
    story["title_copyright_page"]["image_asset"] = dict(asset)
    story["gift_dedication_page"]["image_asset"] = dict(asset)
    story["family_intro_page"]["image_asset"] = dict(asset)
    story["ending_page"]["image_asset"] = dict(asset)
    story["back_cover_page"]["image_asset"] = dict(asset)
    for page in story["story_pages"]:
        page["image_asset"] = dict(asset)

    errors = validate_output.validate_document(data, require_generated_assets=True, base_dir=tmp_path)
    assert any("one-shot Codex App" in error for error in errors)
