#!/usr/bin/env python3
"""校验安安家庭数学图片卡片书 Skill 的 JSON 输出。"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


# 顶层字段、卡片字段和正反面文字字段集中定义，方便对照模板维护。
REQUIRED_TOP_LEVEL_FIELDS = [
    "title",
    "age_range",
    "math_topic",
    "learning_goal",
    "image_generation_mode",
    "card_side_mode",
    "child_character",
    "featured_family_members",
    "image_generation",
    "image_assets",
    "math_cards",
    "parent_guide",
    "print_book_structure",
]

REQUIRED_CARD_FIELDS = [
    "card_id",
    "topic",
    "title",
    "question",
    "answer",
    "image_asset",
]

REQUIRED_CARD_FRONT_FIELDS = ["front_text", "child_task"]
REQUIRED_CARD_BACK_FIELDS = ["answer_text", "parent_prompt", "extension_game"]
REQUIRED_FINAL_FRONT_CARD_FIELDS = ["title_text", "question_text", "equation_text"]
REQUIRED_FINAL_BACK_CARD_FIELDS = ["answer_text", "explanation_text", "equation_text"]
VALID_IMAGE_ASSET_POINTER_FIELDS = ["asset_ref", "asset_path", "asset_url"]


def is_blank(value: Any) -> bool:
    return value is None or (isinstance(value, str) and not value.strip())


def validate_data(data: Any) -> list[str]:
    errors: list[str] = []

    if not isinstance(data, dict):
        return ["root: output must be a JSON object."]

    image_generation_mode = data.get("image_generation_mode")
    card_side_mode = data.get("card_side_mode")

    for field in REQUIRED_TOP_LEVEL_FIELDS:
        if field not in data or is_blank(data[field]):
            errors.append(f"root: missing required field '{field}'.")

    image_generation = data.get("image_generation")
    if image_generation is not None:
        if not isinstance(image_generation, dict):
            errors.append("root.image_generation: must be an object.")
        else:
            if image_generation.get("required") is not True:
                errors.append("root.image_generation.required: must be true.")
            if image_generation.get("source") != "codex_app":
                errors.append("root.image_generation.source: must be 'codex_app'.")

    image_assets = data.get("image_assets")
    if image_assets is not None:
        if not isinstance(image_assets, list) or not image_assets:
            errors.append("root.image_assets: must be a non-empty array.")
        else:
            for index, image_asset in enumerate(image_assets, start=1):
                errors.extend(validate_image_asset(image_asset, f"root.image_assets[{index}]"))

    math_cards = data.get("math_cards")
    if not isinstance(math_cards, list):
        errors.append("root.math_cards: must be a non-empty array.")
        return errors

    if not math_cards:
        errors.append("root.math_cards: must be a non-empty array.")
        return errors

    for index, card in enumerate(math_cards, start=1):
        card_path = f"root.math_cards[{index}]"
        if not isinstance(card, dict):
            errors.append(f"{card_path}: card must be an object.")
            continue

        for field in REQUIRED_CARD_FIELDS:
            if field not in card or is_blank(card[field]):
                errors.append(f"{card_path}: missing required field '{field}'.")

        if "math_expression" in card and not isinstance(card["math_expression"], str):
            errors.append(f"{card_path}.math_expression: must be a string when present.")

        if image_generation_mode == "final_card_image":
            errors.extend(validate_final_card_fields(card, card_path, card_side_mode))
        elif image_generation_mode == "illustration_only":
            if "image_prompt" not in card or is_blank(card.get("image_prompt")):
                errors.append(f"{card_path}: missing required field 'image_prompt' for illustration_only mode.")

        if "image_asset" in card:
            errors.extend(validate_image_asset(card["image_asset"], f"{card_path}.image_asset"))

        card_front = card.get("card_front")
        if card_front is not None:
            if not isinstance(card_front, dict):
                errors.append(f"{card_path}.card_front: must be an object when present.")
            else:
                for field in REQUIRED_CARD_FRONT_FIELDS:
                    if field not in card_front or is_blank(card_front[field]):
                        errors.append(f"{card_path}.card_front: missing required field '{field}'.")

        card_back = card.get("card_back")
        if card_back is not None:
            if not isinstance(card_back, dict):
                errors.append(f"{card_path}.card_back: must be an object when present.")
            else:
                for field in REQUIRED_CARD_BACK_FIELDS:
                    if field not in card_back or is_blank(card_back[field]):
                        errors.append(f"{card_path}.card_back: missing required field '{field}'.")

    return errors


def validate_final_card_fields(card: dict[str, Any], card_path: str, card_side_mode: Any) -> list[str]:
    errors: list[str] = []

    if "final_front_image_prompt" not in card or is_blank(card.get("final_front_image_prompt")):
        errors.append(f"{card_path}: missing required field 'final_front_image_prompt'.")

    front_card_text = card.get("front_card_text")
    if not isinstance(front_card_text, dict):
        errors.append(f"{card_path}: missing required object 'front_card_text'.")
    else:
        for field in REQUIRED_FINAL_FRONT_CARD_FIELDS:
            if field not in front_card_text or is_blank(front_card_text[field]):
                errors.append(f"{card_path}.front_card_text: missing required field '{field}'.")

    if card_side_mode == "front_and_back":
        if "final_back_image_prompt" not in card or is_blank(card.get("final_back_image_prompt")):
            errors.append(f"{card_path}: missing required field 'final_back_image_prompt'.")

        back_card_text = card.get("back_card_text")
        if not isinstance(back_card_text, dict):
            errors.append(f"{card_path}: missing required object 'back_card_text'.")
        else:
            for field in REQUIRED_FINAL_BACK_CARD_FIELDS:
                if field not in back_card_text or is_blank(back_card_text[field]):
                    errors.append(f"{card_path}.back_card_text: missing required field '{field}'.")

    return errors


def validate_image_asset(image_asset: Any, path: str) -> list[str]:
    errors: list[str] = []

    if not isinstance(image_asset, dict):
        return [f"{path}: must be an object."]

    # 成品卡图片必须已经真实生成，并且至少要留下一个可追踪的资源指针。
    if image_asset.get("status") != "generated":
        errors.append(f"{path}.status: must be 'generated'.")

    if image_asset.get("source") != "codex_app":
        errors.append(f"{path}.source: must be 'codex_app'.")

    has_pointer = any(
        isinstance(image_asset.get(field), str) and image_asset.get(field, "").strip()
        for field in VALID_IMAGE_ASSET_POINTER_FIELDS
    )
    if not has_pointer:
        errors.append(f"{path}: must include one of asset_ref, asset_path, or asset_url.")

    return errors


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8-sig") as file:
        return json.load(file)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate an Anan family math picture card book JSON output."
    )
    parser.add_argument("json_file", help="Path to the JSON output file to validate.")
    args = parser.parse_args(argv)

    json_path = Path(args.json_file)
    try:
        data = load_json(json_path)
    except FileNotFoundError:
        print(f"Validation failed: file not found: {json_path}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"Validation failed: invalid JSON: {exc}", file=sys.stderr)
        return 1

    errors = validate_data(data)
    if errors:
        print("Validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("Validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
