#!/usr/bin/env python3
"""校验安安家庭故事绘本 Skill 的 JSON 输出。"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


# 顶层、故事和页面的必填字段放在这里，便于后续统一维护。
TOP_REQUIRED = ["project_title", "batch_generation_mode", "story_count", "stories"]
STORY_REQUIRED = [
    "title",
    "subtitle",
    "age_range",
    "grade_stage",
    "story_theme",
    "story_goal",
    "virtue_focus",
    "novelty_hook",
    "display_mode",
    "image_generation_mode",
    "child_character",
    "family_character_system",
    "featured_family_members",
    "visual_style",
    "story_outline",
    "cover_page",
    "title_copyright_page",
    "gift_dedication_page",
    "family_intro_page",
    "story_pages",
    "ending_page",
    "back_cover_page",
    "parent_guide",
    "print_book_structure",
    "safety_notes",
]
PAGE_REQUIRED = [
    "page_number",
    "page_type",
    "page_title",
    "page_text",
    "scene_description",
    "featured_characters",
    "emotion_tone",
    "illustration_prompt",
    "text_rendering_notes",
    "print_notes",
]
COVER_REQUIRED = ["page_type", "series_name", "book_title", "subtitle", "cover_scene_description"]
TITLE_REQUIRED = ["page_type", "book_title", "prepared_for", "created_by", "use_note", "privacy_note"]
GIFT_REQUIRED = ["page_type", "title", "message", "from_text"]
FAMILY_INTRO_REQUIRED = ["page_type", "title", "intro_text", "featured_members", "closing_text"]
ENDING_REQUIRED = ["page_type", "ending_title", "ending_message", "parent_child_questions", "encouragement"]
BACK_COVER_REQUIRED = ["page_type", "series_name", "back_cover_title", "back_cover_copy"]
PARENT_GUIDE_REQUIRED = ["reading_tone", "questions"]
OUTLINE_REQUIRED = [
    "title",
    "story_theme",
    "story_goal",
    "virtue_focus",
    "novelty_hook",
    "lesson_delivery",
    "family_plot_roles",
    "core_message",
    "beginning",
    "middle",
    "ending",
    "page_count",
]
LESSON_DELIVERY_REQUIRED = ["show_dont_tell_rule", "child_choice", "natural_result"]
FAMILY_PLOT_ROLE_REQUIRED = [
    "member",
    "story_function",
    "plot_moment",
    "relationship_warmth",
    "virtue_support",
]


def _is_blank(value: Any) -> bool:
    return value is None or value == "" or value == [] or value == {}


def _require_mapping_field(errors: list[str], mapping: dict[str, Any], field: str, path: str) -> None:
    if field not in mapping or _is_blank(mapping[field]):
        errors.append(f"{path}: missing or empty required field '{field}'")


def _require_object(errors: list[str], mapping: dict[str, Any], field: str, path: str) -> dict[str, Any] | None:
    value = mapping.get(field)
    if not isinstance(value, dict) or not value:
        errors.append(f"{path}.{field}: must be a non-empty object")
        return None
    return value


def _require_fields(errors: list[str], mapping: dict[str, Any], fields: list[str], path: str) -> None:
    for field in fields:
        _require_mapping_field(errors, mapping, field, path)


def _has_asset_reference(asset: dict[str, Any]) -> bool:
    return any(not _is_blank(asset.get(field)) for field in ("asset_path", "asset_url", "asset_ref"))


def _looks_like_image(path: Path) -> bool:
    try:
        with path.open("rb") as file:
            header = file.read(16)
    except OSError:
        return False
    return (
        header.startswith(b"\x89PNG\r\n\x1a\n")
        or header.startswith(b"\xff\xd8\xff")
        or (header.startswith(b"RIFF") and header[8:12] == b"WEBP")
    )


def _validate_image_asset(
    errors: list[str],
    container: dict[str, Any],
    path: str,
    *,
    text_in_image: bool | None,
    base_dir: Path | None,
    require_model_generated_final_page: bool = False,
) -> None:
    # 图片成品是这个 Skill 的核心交付物，所以不仅要有状态，还要能指向真实资源。
    asset = container.get("image_asset")
    if not isinstance(asset, dict) or not asset:
        errors.append(f"{path}.image_asset: required when --require-generated-assets is used")
        return

    if asset.get("status") != "generated":
        errors.append(f"{path}.image_asset.status: expected 'generated', got {asset.get('status')!r}")

    if _is_blank(asset.get("source")):
        errors.append(f"{path}.image_asset.source: required")

    if not _has_asset_reference(asset):
        errors.append(f"{path}.image_asset: requires asset_path, asset_url, or asset_ref")

    if text_in_image is not None and asset.get("text_in_image") is not text_in_image:
        errors.append(f"{path}.image_asset.text_in_image: expected {text_in_image!r}")

    if require_model_generated_final_page and asset.get("source") not in {"codex_app", "built_in_image_gen"}:
        errors.append(
            f"{path}.image_asset.source: expected one-shot Codex App image generation for final page"
        )

    asset_path = asset.get("asset_path")
    if asset_path and base_dir is not None:
        resolved = Path(asset_path)
        if not resolved.is_absolute():
            resolved = base_dir / resolved
        if not resolved.exists():
            errors.append(f"{path}.image_asset.asset_path: file does not exist: {asset_path}")
        elif not _looks_like_image(resolved):
            errors.append(f"{path}.image_asset.asset_path: file is not a supported image: {asset_path}")


def validate_document(
    data: Any,
    *,
    require_generated_assets: bool = False,
    base_dir: Path | None = None,
) -> list[str]:
    # 主校验流程：先检查顶层结构，再逐本故事、逐页内容继续下钻。
    errors: list[str] = []

    if not isinstance(data, dict):
        return ["$: document must be a JSON object"]

    for field in TOP_REQUIRED:
        _require_mapping_field(errors, data, field, "$")

    stories = data.get("stories")
    if not isinstance(stories, list) or not stories:
        errors.append("$.stories: must be a non-empty array")
        return errors

    story_count = data.get("story_count")
    if story_count != len(stories):
        errors.append(f"$.story_count: expected {len(stories)}, got {story_count!r}")

    batch_mode = data.get("batch_generation_mode")
    if batch_mode != "single_book" or len(stories) > 1:
        if "batch_summary" not in data or _is_blank(data.get("batch_summary")):
            errors.append("$.batch_summary: required for batch generation mode")

    root_image_mode = data.get("image_generation_mode")

    for story_index, story in enumerate(stories):
        story_path = f"$.stories[{story_index}]"
        if not isinstance(story, dict):
            errors.append(f"{story_path}: story must be an object")
            continue

        for field in STORY_REQUIRED:
            _require_mapping_field(errors, story, field, story_path)

        pages = story.get("story_pages")
        if not isinstance(pages, list) or not pages:
            errors.append(f"{story_path}.story_pages: must be a non-empty array")
            continue

        outline = story.get("story_outline")
        if isinstance(outline, dict):
            _require_fields(errors, outline, OUTLINE_REQUIRED, f"{story_path}.story_outline")
            lesson_delivery = outline.get("lesson_delivery")
            if isinstance(lesson_delivery, dict):
                _require_fields(
                    errors,
                    lesson_delivery,
                    LESSON_DELIVERY_REQUIRED,
                    f"{story_path}.story_outline.lesson_delivery",
                )
            else:
                errors.append(f"{story_path}.story_outline.lesson_delivery: must be a non-empty object")

            family_plot_roles = outline.get("family_plot_roles")
            if not isinstance(family_plot_roles, list) or not family_plot_roles:
                errors.append(f"{story_path}.story_outline.family_plot_roles: must be a non-empty array")
            else:
                for role_index, role in enumerate(family_plot_roles):
                    role_path = f"{story_path}.story_outline.family_plot_roles[{role_index}]"
                    if not isinstance(role, dict):
                        errors.append(f"{role_path}: must be an object")
                        continue
                    _require_fields(errors, role, FAMILY_PLOT_ROLE_REQUIRED, role_path)

            featured_members = story.get("featured_family_members")
            if isinstance(featured_members, list) and isinstance(family_plot_roles, list):
                role_members = [role.get("member", "") for role in family_plot_roles if isinstance(role, dict)]
                for member in featured_members:
                    member_text = str(member)
                    display_name = member_text[:2] if len(member_text) > 2 else member_text
                    if not any(member_text in str(role_member) or display_name in str(role_member) for role_member in role_members):
                        errors.append(
                            f"{story_path}.story_outline.family_plot_roles: missing plot role for featured member {member!r}"
                        )

        if isinstance(outline, dict) and isinstance(outline.get("page_count"), int):
            expected_page_count = outline["page_count"]
            if expected_page_count != len(pages):
                errors.append(
                    f"{story_path}.story_outline.page_count: expected {len(pages)} to match story_pages, "
                    f"got {expected_page_count}"
                )

        image_mode = story.get("image_generation_mode", root_image_mode)
        for page_index, page in enumerate(pages):
            page_path = f"{story_path}.story_pages[{page_index}]"
            if not isinstance(page, dict):
                errors.append(f"{page_path}: page must be an object")
                continue
            _require_fields(errors, page, PAGE_REQUIRED, page_path)
            if image_mode == "final_page_image":
                _require_mapping_field(errors, page, "final_page_image_prompt", page_path)
                if require_generated_assets:
                    _validate_image_asset(
                        errors,
                        page,
                        page_path,
                        text_in_image=True,
                        base_dir=base_dir,
                        require_model_generated_final_page=True,
                    )
            elif image_mode == "illustration_only" and require_generated_assets:
                _validate_image_asset(errors, page, page_path, text_in_image=False, base_dir=base_dir)

        cover_page = _require_object(errors, story, "cover_page", story_path)
        if cover_page is not None:
            _require_fields(errors, cover_page, COVER_REQUIRED, f"{story_path}.cover_page")
            has_cover_prompt = not _is_blank(cover_page.get("final_cover_image_prompt")) or not _is_blank(
                cover_page.get("illustration_prompt")
            )
            if not has_cover_prompt:
                errors.append(
                    f"{story_path}.cover_page: requires at least one of "
                    "'final_cover_image_prompt' or 'illustration_prompt'"
                )
            if require_generated_assets:
                _validate_image_asset(
                    errors,
                    cover_page,
                    f"{story_path}.cover_page",
                    text_in_image=image_mode == "final_page_image",
                    base_dir=base_dir,
                    require_model_generated_final_page=image_mode == "final_page_image",
                )

        title_page = _require_object(errors, story, "title_copyright_page", story_path)
        if title_page is not None:
            _require_fields(errors, title_page, TITLE_REQUIRED, f"{story_path}.title_copyright_page")
            if require_generated_assets and image_mode == "final_page_image":
                _validate_image_asset(
                    errors,
                    title_page,
                    f"{story_path}.title_copyright_page",
                    text_in_image=True,
                    base_dir=base_dir,
                    require_model_generated_final_page=True,
                )

        gift_page = _require_object(errors, story, "gift_dedication_page", story_path)
        if gift_page is not None:
            _require_fields(errors, gift_page, GIFT_REQUIRED, f"{story_path}.gift_dedication_page")
            if require_generated_assets and image_mode == "final_page_image":
                _validate_image_asset(
                    errors,
                    gift_page,
                    f"{story_path}.gift_dedication_page",
                    text_in_image=True,
                    base_dir=base_dir,
                    require_model_generated_final_page=True,
                )

        family_intro_page = _require_object(errors, story, "family_intro_page", story_path)
        if family_intro_page is not None:
            _require_fields(errors, family_intro_page, FAMILY_INTRO_REQUIRED, f"{story_path}.family_intro_page")
            if require_generated_assets:
                _validate_image_asset(
                    errors,
                    family_intro_page,
                    f"{story_path}.family_intro_page",
                    text_in_image=image_mode == "final_page_image",
                    base_dir=base_dir,
                    require_model_generated_final_page=image_mode == "final_page_image",
                )

        ending_page = _require_object(errors, story, "ending_page", story_path)
        if ending_page is not None:
            _require_fields(errors, ending_page, ENDING_REQUIRED, f"{story_path}.ending_page")
            if require_generated_assets:
                _validate_image_asset(
                    errors,
                    ending_page,
                    f"{story_path}.ending_page",
                    text_in_image=image_mode == "final_page_image",
                    base_dir=base_dir,
                    require_model_generated_final_page=image_mode == "final_page_image",
                )

        back_cover_page = _require_object(errors, story, "back_cover_page", story_path)
        if back_cover_page is not None:
            _require_fields(errors, back_cover_page, BACK_COVER_REQUIRED, f"{story_path}.back_cover_page")
            if require_generated_assets:
                _validate_image_asset(
                    errors,
                    back_cover_page,
                    f"{story_path}.back_cover_page",
                    text_in_image=image_mode == "final_page_image",
                    base_dir=base_dir,
                    require_model_generated_final_page=image_mode == "final_page_image",
                )

        parent_guide = story.get("parent_guide")
        if isinstance(parent_guide, dict):
            _require_fields(errors, parent_guide, PARENT_GUIDE_REQUIRED, f"{story_path}.parent_guide")

    return errors


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    require_generated_assets = False
    if "--require-generated-assets" in argv:
        require_generated_assets = True
        argv = [arg for arg in argv if arg != "--require-generated-assets"]

    if len(argv) != 1:
        print(
            "Usage: python scripts/validate_output.py [--require-generated-assets] <output.json>",
            file=sys.stderr,
        )
        return 2

    path = Path(argv[0])
    try:
        data = load_json(path)
    except FileNotFoundError:
        print(f"Validation failed: file not found: {path}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"Validation failed: invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
        return 1

    errors = validate_document(
        data,
        require_generated_assets=require_generated_assets,
        base_dir=path.parent,
    )
    if errors:
        print("Validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("Validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
