#!/usr/bin/env python3
"""校验儿童古诗词识字绘本 Skill 包的结构、示例和关键规则。"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


# 这些文件共同构成一个可公开分发、可直接安装的 Skill 包最小集合。
REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "agents/openai.yaml",
    "templates/input_template.json",
    "templates/output_template.md",
    "templates/poem_book_output_schema.json",
    "examples/input_example.json",
    "examples/output_example.md",
    "examples/output_example.json",
    "resources/safety_rules.md",
    "scripts/make_batch.py",
    "scripts/validate_skill_package.py",
]

REQUIRED_SKILL_TERMS = [
    "什么时候使用",
    "默认分龄规则",
    "输出内容结构",
    "title_copyright_page",
    "back_cover_page",
    "print_book_structure",
    "page_order",
    "print_production_notes",
    "optional_bonus_page",
    "batch_generation_mode",
    "生成规则",
    "识字卡规则",
    "推荐古诗",
    "视觉风格规则",
    "安全规则",
    "Codex App",
    "最终图片成品",
    "完整诗词、拼音、识字卡正文、标签、亲子互动文字都必须直接写在图片里",
]

REQUIRED_OUTPUT_TERMS = [
    "《安安和月亮的悄悄话》",
    "8 页",
    "title_copyright_page",
    "back_cover_page",
    "optional_bonus_page",
    "print_book_structure",
    "print_production_notes",
    "batch_generation_mode",
    "识字卡片",
    "亲子互动问题",
    "家长陪读建议",
    "可打印版本说明",
]

REQUIRED_SAFETY_TERMS = [
    "不收集儿童真实身份信息",
    "照片上传必须可选",
    "默认使用昵称",
    "学校",
    "住址",
    "电话",
    "不生成危险行为引导",
    "不生成恐怖惊吓内容",
    "不生成过度营销内容",
    "不生成真实二维码",
    "ISBN",
]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def require(condition: bool, failures: list[str], message: str) -> None:
    if not condition:
        failures.append(message)


def validate_json(path: Path, failures: list[str]) -> Any:
    try:
        return json.loads(read_text(path))
    except Exception as exc:
        failures.append(f"{path.name} is not valid JSON: {exc}")
        return None


def main(argv: list[str] | None = None) -> int:
    root = Path(argv[0] if argv else ".").resolve()
    failures: list[str] = []

    # 先查文件是否齐，再查文档术语、示例内容和安全约束是否一致。
    for rel in REQUIRED_FILES:
        require((root / rel).exists(), failures, f"missing required file: {rel}")

    skill = read_text(root / "SKILL.md") if (root / "SKILL.md").exists() else ""
    for term in REQUIRED_SKILL_TERMS:
        require(term in skill, failures, f"SKILL.md missing term: {term}")
    require("宫崎骏风格" in skill and "迪士尼风格" in skill, failures, "SKILL.md should explicitly forbid protected style names")
    require("不强制上传孩子照片" in skill, failures, "SKILL.md must state photo upload is not required")
    require("Codex App" in skill and "OPENAI_API_KEY" not in skill, failures, "SKILL.md should use Codex App without API-key dependency")
    forbidden = ["不依赖图片模型生成长中文", "排版脚本稳定输出", "排版系统写入"]
    for term in forbidden:
        require(term not in skill, failures, f"SKILL.md contains outdated generation rule: {term}")

    safety = read_text(root / "resources" / "safety_rules.md") if (root / "resources" / "safety_rules.md").exists() else ""
    for term in REQUIRED_SAFETY_TERMS:
        require(term in safety, failures, f"safety_rules.md missing term: {term}")

    input_data = validate_json(root / "examples" / "input_example.json", failures)
    if isinstance(input_data, dict):
        require(input_data.get("child", {}).get("nickname") == "安安", failures, "input example child nickname must be 安安")
        require(input_data.get("child", {}).get("age") == "4岁", failures, "input example age must be 4岁")
        require(input_data.get("poem", {}).get("title") == "静夜思", failures, "input example poem must be 静夜思")
        require(input_data.get("book", {}).get("story_page_count") == 8, failures, "input example story_page_count must be 8")
        require(input_data.get("book", {}).get("include_title_copyright_page") is True, failures, "input example must include title copyright page")
        require(input_data.get("book", {}).get("include_back_cover_page") is True, failures, "input example must include back cover page")
        require(input_data.get("generation", {}).get("image_provider") == "codex_app", failures, "input example image provider must be codex_app")

    template_data = validate_json(root / "templates" / "input_template.json", failures)
    if isinstance(template_data, dict):
        require("child" in template_data and "poem" in template_data and "book" in template_data, failures, "input template missing child/poem/book sections")
        require(template_data.get("book", {}).get("include_title_copyright_page") is True, failures, "input template must include title copyright page option")
        require(template_data.get("book", {}).get("include_back_cover_page") is True, failures, "input template must include back cover page option")

    schema_data = validate_json(root / "templates" / "poem_book_output_schema.json", failures)
    if isinstance(schema_data, dict):
        required = set(schema_data.get("required", []))
        for key in ["title_copyright_page", "back_cover_page", "print_book_structure", "print_production_notes", "page_order", "batch_generation_mode"]:
            require(key in required or key in schema_data.get("properties", {}), failures, f"schema missing {key}")

    output = read_text(root / "examples" / "output_example.md") if (root / "examples" / "output_example.md").exists() else ""
    for term in REQUIRED_OUTPUT_TERMS:
        require(term in output, failures, f"output example missing term: {term}")
    require(output.count("|") > 40, failures, "output example should include a complete page table")
    require(output.count('"character"') >= 6, failures, "output example should include at least 6 literacy cards")
    require("Codex App" in output and "最终成品" in output, failures, "output example must require direct final image generation")

    output_json = validate_json(root / "examples" / "output_example.json", failures)
    if isinstance(output_json, dict):
        for key in ["cover_page", "title_copyright_page", "story_pages", "literacy_card_pages", "parent_child_activity_pages", "ending_page", "back_cover_page", "optional_bonus_page", "print_book_structure", "batch_generation_mode"]:
            require(key in output_json, failures, f"output_example.json missing {key}")
        require(len(output_json.get("story_pages", [])) == 8, failures, "output_example.json must include 8 story pages")
        require(len(output_json.get("literacy_cards", [])) >= 6, failures, "output_example.json must include at least 6 literacy cards")
        output_json_text = json.dumps(output_json, ensure_ascii=False)
        require('"isbn"' not in output_json_text.lower() and "978-" not in output_json_text, failures, "output_example.json must not include fake ISBN field or number")

    result = {
        "status": "passed" if not failures else "failed",
        "root": str(root),
        "checked_files": len(REQUIRED_FILES),
        "failures": failures,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not failures else 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
