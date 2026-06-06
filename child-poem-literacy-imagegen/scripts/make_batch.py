#!/usr/bin/env python3
"""为儿童古诗词识字绘本规划批量任务，并核验最终整页成品图。"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any


SKILL_DIR = Path(__file__).resolve().parents[1]
DEFAULT_PROFILE = SKILL_DIR / "references" / "child-profile.yaml"
DEFAULT_COUNT = 10


# 内置古诗库主要服务 auto 模式和批量规划，避免每次都从零准备题材。
POEMS: list[dict[str, Any]] = [
    {
        "key": "goose",
        "title": "咏鹅",
        "author": "骆宾王",
        "age": "3-5岁",
        "text": "鹅，鹅，鹅，曲项向天歌。白毛浮绿水，红掌拨清波。",
        "pinyin": "é, é, é. qū xiàng xiàng tiān gē. bái máo fú lǜ shuǐ. hóng zhǎng bō qīng bō.",
        "focus": ["鹅", "白", "水", "红", "歌", "掌"],
        "scene": "池塘、小鹅、绿水、红掌",
        "question": "小鹅的脚在哪里？",
    },
    {
        "key": "spring-dawn",
        "title": "春晓",
        "author": "孟浩然",
        "age": "4-6岁",
        "text": "春眠不觉晓，处处闻啼鸟。夜来风雨声，花落知多少。",
        "pinyin": "chūn mián bù jué xiǎo. chù chù wén tí niǎo. yè lái fēng yǔ shēng. huā luò zhī duō shǎo.",
        "focus": ["春", "鸟", "花", "雨", "声", "晓"],
        "scene": "春天早晨、花草、小鸟、细雨",
        "question": "你听见小鸟叫了吗？",
    },
    {
        "key": "quiet-night",
        "title": "静夜思",
        "author": "李白",
        "age": "4-7岁",
        "text": "床前明月光，疑是地上霜。举头望明月，低头思故乡。",
        "pinyin": "chuáng qián míng yuè guāng. yí shì dì shàng shuāng. jǔ tóu wàng míng yuè. dī tóu sī gù xiāng.",
        "focus": ["月", "光", "头", "乡", "明", "夜"],
        "scene": "月光小窗、安静房间、亲子陪读",
        "question": "月光从哪里照进来？",
    },
    {
        "key": "painting",
        "title": "画",
        "author": "传统启蒙诗",
        "age": "4-6岁",
        "text": "远看山有色，近听水无声。春去花还在，人来鸟不惊。",
        "pinyin": "yuǎn kàn shān yǒu sè. jìn tīng shuǐ wú shēng. chūn qù huā hái zài. rén lái niǎo bù jīng.",
        "focus": ["画", "山", "水", "花", "鸟", "色"],
        "scene": "孩子讲解一幅山水花鸟画",
        "question": "哪些东西在画里不会动？",
    },
    {
        "key": "farmers",
        "title": "悯农",
        "author": "李绅",
        "age": "5-7岁",
        "text": "锄禾日当午，汗滴禾下土。谁知盘中餐，粒粒皆辛苦。",
        "pinyin": "chú hé rì dāng wǔ. hàn dī hé xià tǔ. shuí zhī pán zhōng cān. lì lì jiē xīn kǔ.",
        "focus": ["米", "田", "汗", "粒", "农", "辛"],
        "scene": "稻田、米粒、餐桌感谢",
        "question": "米饭从哪里来？",
    },
    {
        "key": "stork-tower",
        "title": "登鹳雀楼",
        "author": "王之涣",
        "age": "5-7岁",
        "text": "白日依山尽，黄河入海流。欲穷千里目，更上一层楼。",
        "pinyin": "bái rì yī shān jìn. huáng hé rù hǎi liú. yù qióng qiān lǐ mù. gèng shàng yī céng lóu.",
        "focus": ["山", "日", "河", "海", "楼", "目"],
        "scene": "登高看山河、安全观景台",
        "question": "站高以后看到了什么？",
    },
    {
        "key": "pond-play",
        "title": "池上",
        "author": "白居易",
        "age": "4-6岁",
        "text": "小娃撑小艇，偷采白莲回。不解藏踪迹，浮萍一道开。",
        "pinyin": "xiǎo wá chēng xiǎo tǐng. tōu cǎi bái lián huí. bù jiě cáng zōng jì. fú píng yī dào kāi.",
        "focus": ["池", "莲", "小", "船", "采", "白"],
        "scene": "小船、莲叶、池塘",
        "question": "小船走过哪里？",
    },
    {
        "key": "little-pond",
        "title": "小池",
        "author": "杨万里",
        "age": "4-6岁",
        "text": "泉眼无声惜细流，树阴照水爱晴柔。小荷才露尖尖角，早有蜻蜓立上头。",
        "pinyin": "quán yǎn wú shēng xī xì liú. shù yīn zhào shuǐ ài qíng róu. xiǎo hé cái lù jiān jiān jiǎo. zǎo yǒu qīng tíng lì shàng tóu.",
        "focus": ["荷", "池", "水", "树", "蜓", "尖"],
        "scene": "小池、荷尖、蜻蜓",
        "question": "蜻蜓停在哪里？",
    },
    {
        "key": "river-snow",
        "title": "江雪",
        "author": "柳宗元",
        "age": "6-7岁",
        "text": "千山鸟飞绝，万径人踪灭。孤舟蓑笠翁，独钓寒江雪。",
        "pinyin": "qiān shān niǎo fēi jué. wàn jìng rén zōng miè. gū zhōu suō lì wēng. dú diào hán jiāng xuě.",
        "focus": ["雪", "江", "舟", "翁", "寒", "独"],
        "scene": "雪天远景、安静江面",
        "question": "这首诗为什么很安静？",
    },
    {
        "key": "wind",
        "title": "风",
        "author": "李峤",
        "age": "4-6岁",
        "text": "解落三秋叶，能开二月花。过江千尺浪，入竹万竿斜。",
        "pinyin": "jiě luò sān qiū yè. néng kāi èr yuè huā. guò jiāng qiān chǐ làng. rù zhú wàn gān xié.",
        "focus": ["风", "叶", "花", "竹", "江", "浪"],
        "scene": "树叶、花、竹子、水波",
        "question": "看不见的风藏在哪里？",
    },
]


PAGE_TYPES = [
    "cover_page",
    "story_page",
    "poem_scene_page",
    "literacy_card_page",
    "literacy_game_page",
    "parent_child_activity_page",
    "parent_child_reading_page",
    "ending_page",
]

AUTO_PRODUCTS = [
    {"poem_key": "goose", "title": "咏鹅封面识字页", "focus": ["鹅", "白", "水", "红", "歌", "掌"], "page_type": "cover_page"},
    {"poem_key": "spring-dawn", "title": "春天醒来了", "focus": ["春", "鸟", "花", "雨", "声", "晓"], "page_type": "story_page"},
    {"poem_key": "quiet-night", "title": "月光小窗", "focus": ["月", "光", "头", "乡", "明", "夜"], "page_type": "parent_child_reading_page"},
    {"poem_key": "painting", "title": "会讲故事的画", "focus": ["画", "山", "水", "花", "鸟", "色"], "page_type": "story_page"},
    {"poem_key": "farmers", "title": "米粒从哪里来", "focus": ["米", "田", "汗", "粒", "农", "辛"], "page_type": "parent_child_reading_page"},
    {"poem_key": "stork-tower", "title": "一起看山河", "focus": ["山", "日", "河", "海", "楼", "目"], "page_type": "poem_scene_page"},
    {"poem_key": "pond-play", "title": "莲叶小船找字", "focus": ["池", "莲", "小", "船", "采", "白"], "page_type": "literacy_game_page"},
    {"poem_key": "little-pond", "title": "小荷探头", "focus": ["荷", "池", "水", "树", "蜓", "尖"], "page_type": "poem_scene_page"},
    {"poem_key": "river-snow", "title": "雪江静静看", "focus": ["雪", "江", "舟", "翁", "寒", "独"], "page_type": "parent_child_reading_page"},
    {"poem_key": "wind", "title": "看不见的风", "focus": ["风", "叶", "花", "竹", "江", "浪"], "page_type": "ending_page"},
]


def read_profile(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8-sig") if path.exists() else ""
    profile = {
        "nickname": "安安",
        "full_name": "",
        "age": "4岁",
        "age_group": "4-5岁",
        "interests": ["动物", "海洋生物", "大自然", "彩虹"],
        "colors": ["明亮暖色", "彩虹色"],
        "appearance": "可爱的幼儿园孩子，圆脸，明亮眼睛，亲切表情",
        "clothing": "黄色小外套或柔和童装，根据页面主题可加入粉色、蓝色或彩虹小配饰",
        "father": "士林",
        "mother": "徐贞",
        "companions": ["子辰", "琪琪", "航航", "雨涵"],
    }
    if "full_name:" in text and "安知" in text:
        profile["full_name"] = "安知"
    return profile


def age_rule(age_group: str) -> dict[str, Any]:
    if "3-4" in age_group:
        return {"max_words": 25, "char_count": "4-6个汉字", "tasks": "看图、听读、找一找"}
    if "5-7" in age_group:
        return {"max_words": 50, "char_count": "8-10个汉字", "tasks": "朗读、背诵、表达"}
    return {"max_words": 35, "char_count": "6-8个汉字", "tasks": "简单问答、看图识字"}


def product_title(index: int, poem: dict[str, Any]) -> str:
    return f"{index:02d}-{poem['title']}识字绘本页"


def build_prompt(profile: dict[str, Any], poem: dict[str, Any], page_type: str, index: int, product_title_text: str, focus_chars: list[str]) -> str:
    focus = "、".join(focus_chars)
    nickname = profile["nickname"]
    full = f"（大名：{profile['full_name']}）" if profile.get("full_name") else ""
    age = profile["age"]
    rule = age_rule(profile["age_group"])
    return (
        f"请直接生成一张最终成品图片，不需要后期排版或二次加字。"
        f"竖版 A4 / A5 / 210mm 方形儿童古诗词识字绘本页面，适合打印装订。页面类型：{page_type}。"
        f"页面标题：《{product_title_text}》。"
        f"主角必须是{nickname}{full}，{age}，外貌：{profile['appearance']}，服装：{profile['clothing']}。"
        f"家庭陪伴逻辑：爸爸士林、妈妈徐贞陪{nickname}学习古诗和识字；可自然加入子辰、琪琪、航航、雨涵作为陪伴角色，但不要拥挤。"
        f"页面必须完整写入以下文字内容，文字要清晰可读、不要错字、不要乱码："
        f"古诗：《{poem['title']}》；作者：{poem['author']}；原文：{poem['text']}；拼音：{poem['pinyin']}。"
        f"短解析：这首诗把{poem['scene']}画成一幅温暖的小画，安安可以先看图，再读诗，再找字。"
        f"识字重点：{focus}。"
        f"识字卡区域必须包含每个重点字的大字、拼音、常见组词或简单解释。"
        f"亲子互动问题：{poem['question']}。"
        f"页面文字控制：适合{profile['age_group']}，每页说明文字不超过{rule['max_words']}字，表达儿童化，不制造学习压力。"
        f"画面场景：{poem['scene']}。{nickname}正在和爸爸妈妈一起看图读诗、找字、贴标签，表情开心、专注、温暖。"
        f"版式要更和谐美观，不要堆满信息：顶部标题区占约12%，中上部主画面区占约42%，下半部分分成三张圆角卡片。"
        f"第一张卡片是古诗区：每一句诗词上方直接放对应拼音，拼音小一号、颜色柔和，诗句大一号、清晰易读。"
        f"第二张卡片是识字卡区：重点字做成贴纸小卡，排列整齐，留足空白。"
        f"第三张卡片是短解析+亲子互动区：解析只写1-2句儿童化短句，旁边放亲子问题。"
        f"整体留白充足、层级清楚、重要文字距离裁切边至少8-10mm，边距适合装订；所有文字和标签直接画在图片里。"
        f"画风：温馨水彩儿童绘本 + 识字小报风，柔和 3D 立体质感，适度景深，贴纸风标签，高饱和暖色，清晰轮廓，适合儿童阅读。"
        f"儿童安全要求：积极、温暖、安全；不要恐怖、暴力、危险动作、成人内容、学习焦虑、商业诱导、学校住址电话等隐私信息；不要使用受保护风格名称；不要水印。"
    )


def build_title_copyright_prompt(profile: dict[str, Any], book_title: str, poem_titles: list[str]) -> str:
    nickname = profile["nickname"]
    poems = "、".join(poem_titles)
    return (
        "请直接生成一张最终成品图片，不需要后期排版或二次加字。"
        "页面类型：title_copyright_page，放在封面之后、正文之前。"
        f"书名：《{book_title}》；系列名：宝宝古诗识字绘本；孩子昵称：{nickname}；古诗标题：{poems}。"
        f"必须直接写入：根据古诗《{poems}》创作；为{nickname}创作的专属古诗识字绘本；适合4岁+亲子共读；"
        "本绘本将古诗意境、儿童识字和亲子共读结合，适合家庭陪伴阅读；"
        "本册内容仅供家庭亲子阅读、学习和个人打印使用；"
        "本册默认使用孩子昵称，不包含学校、住址、电话等个人隐私信息；"
        "建议家长陪伴孩子慢慢读、指一指、说一说，不要求一次记住所有内容。"
        "排版建议：书名居中，信息区简洁排列，下方保留家长手写日期和第几本古诗绘本区域，整页留白充足，适合黑白打印也能阅读。"
        "不要出现出版发行、ISBN、正式出版物、出版社、地址、电话、真实二维码或复杂法律条款。"
        "画风：温馨水彩儿童绘本，月亮、彩虹或小兔子小装饰，正式但温暖，适合打印扉页/版权页。"
    )


def build_back_cover_prompt(profile: dict[str, Any], poem_titles: list[str], focus_chars: list[str], next_book: str = "春晓") -> str:
    nickname = profile["nickname"]
    poems = "、".join(poem_titles)
    chars = "、".join(focus_chars[:12])
    return (
        "请直接生成一张最终成品图片，不需要后期排版或二次加字。"
        "页面类型：back_cover_page，用于整本册子的最后一页。"
        "必须直接写入：系列名：宝宝古诗识字绘本；标题：下一次，我们再一起走进一首诗；"
        "文案：每一首古诗，都是一个小小的世界。和孩子一起读、一起看、一起认字，把美好的句子慢慢留在心里。"
        f"本册回顾：这一册，我们和{nickname}一起走进了《{poems}》的诗意世界。"
        f"识字回顾：本册认识了：{chars}。"
        f"下一本推荐：《{next_book}》。"
        "亲子共读日期：____年__月__日  家长签名：________；第____本古诗识字绘本；二维码预留区。"
        "封底小插图：孩子主角的简化背影或侧影，与本册古诗呼应的元素，安静、温暖、结束感，大面积留白，儿童绘本统一画风，适合印刷封底。"
        "不要生成真实二维码，不直接催促购买，不对孩子说让爸爸妈妈买下一本，不出现商业营销。"
    )


def build_bonus_page_prompt(profile: dict[str, Any]) -> str:
    nickname = profile["nickname"]
    return (
        "请直接生成一张最终成品图片，不需要后期排版或二次加字。"
        "页面类型：bonus_page，标题：我的古诗小打卡。"
        "必须直接写入：我和家人一起读了这首诗：□ 第1遍 □ 第2遍 □ 第3遍；"
        f"请{nickname}画一画今天最喜欢的画面；家长记录：__________。"
        "作为补页使用，让总页数更适合装订。温馨水彩儿童绘本风，大面积留白，不包含真实个人信息。"
    )


def build_book_pages(profile: dict[str, Any], jobs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    poem_titles = []
    focus_chars = []
    for job in jobs:
        title = job["poem"]["title"]
        if title not in poem_titles:
            poem_titles.append(title)
        for char in job["required_text"]["characters"]:
            if char not in focus_chars:
                focus_chars.append(char)
    book_title = f"{profile['nickname']}的古诗识字绘本"
    common = {
        "provider": "codex-app",
        "final_image_only": True,
        "print_size": "A5 or 210mm square or A4 portrait",
        "child": {
            "nickname": profile["nickname"],
            "full_name": profile.get("full_name", ""),
            "age": profile["age"],
            "age_group": profile["age_group"],
        },
        "family_cast": {
            "father": profile["father"],
            "mother": profile["mother"],
            "optional_companions": profile["companions"],
        },
    }
    return [
        {
            **common,
            "id": "00-title-copyright-page",
            "product_number": 0,
            "product_title": "扉页版权页",
            "page_type": "title_copyright_page",
            "image_prompt": build_title_copyright_prompt(profile, book_title, poem_titles),
            "visual_checklist": [
                "页面类型是扉页/版权页",
                "包含书名、系列名、孩子昵称、古诗标题",
                "包含家庭使用说明和隐私说明",
                "没有出版发行、ISBN、出版社、地址、电话",
                "留白充足，适合打印",
            ],
        },
        {
            **common,
            "id": "99-back-cover-page",
            "product_number": 99,
            "product_title": "封底页",
            "page_type": "back_cover_page",
            "image_prompt": build_back_cover_prompt(profile, poem_titles, focus_chars),
            "visual_checklist": [
                "页面类型是封底页",
                "包含温柔收尾文案、系列名、识字回顾、下一本推荐",
                "包含亲子签名/打卡区域",
                "只预留二维码区域，不生成真实二维码",
                "画面安静、留白充足，不像封面一样抢眼",
            ],
        },
        {
            **common,
            "id": "98-bonus-page",
            "product_number": 98,
            "product_title": "我的古诗小打卡",
            "page_type": "bonus_page",
            "image_prompt": build_bonus_page_prompt(profile),
            "visual_checklist": [
                "页面类型是可选打卡补页",
                "包含三遍朗读打卡框",
                "包含宝宝绘画区和家长记录区",
                "不包含儿童敏感信息",
                "留白充足，适合补页装订",
            ],
        },
    ]


def build_batch_generation_mode(jobs: list[dict[str, Any]], book_pages: list[dict[str, Any]]) -> dict[str, Any]:
    poem_count = len({job["poem"]["title"] for job in jobs})
    teaching_page_count = len(jobs)
    expected = teaching_page_count + len(book_pages)
    if poem_count == teaching_page_count:
        return {
            "mode": "anthology_light_batch",
            "poem_count": poem_count,
            "formula": "总图片数 = 诗的数量 + 3",
            "expected_image_count": expected,
            "explanation": f"{poem_count}首诗合集轻量版：每首诗1张教学页，另加扉页/版权页、封底页、打卡补页。",
        }
    return {
        "mode": "single_poem_light_batch",
        "poem_count": poem_count,
        "formula": "总图片数 = 教学页数量 + 3",
        "expected_image_count": expected,
        "explanation": f"单首诗轻量扩展版：当前生成{teaching_page_count}张教学页，另加扉页/版权页、封底页、打卡补页。",
    }


def build_print_book_structure(jobs: list[dict[str, Any]], book_pages: list[dict[str, Any]], batch_mode: dict[str, Any]) -> dict[str, Any]:
    return {
        "book_format": "printable_picture_book",
        "recommended_size": "A5 或 210mm x 210mm 方形绘本",
        "orientation": "portrait 或 square",
        "binding_suggestion": "骑马钉、胶装或环装",
        "page_order": [
            "cover_page",
            "title_copyright_page",
            "story_pages",
            "literacy_card_pages",
            "parent_child_activity_pages",
            "ending_page",
            "back_cover_page",
            "optional_bonus_page",
        ],
        "minimum_page_count": 12,
        "recommended_page_count": 16,
        "batch_generation_mode": {
            "mode": batch_mode["mode"],
            "formula": batch_mode["formula"],
            "example": f"{batch_mode['poem_count']}首诗 = {batch_mode['expected_image_count']}张图",
        },
        "bleed_suggestion": "如需专业印刷，建议四周预留3mm出血。",
        "safe_margin_suggestion": "重要文字距离裁切边至少8-10mm。",
        "image_resolution_suggestion": "用于打印的插图建议使用高清图，优先保证人物和文字区域清晰。",
        "font_suggestion": "正文使用圆润、清晰、适合儿童阅读的字体；标题可以更童趣，但不要影响识别。",
        "color_suggestion": "使用柔和低饱和色，避免大面积刺眼高饱和颜色。",
        "paper_suggestion": "家庭打印可用较厚哑光纸；正式装订可用铜版纸、哑粉纸或高白道林纸。",
        "export_notes": "导出 PDF 时建议每页单独成页，不要把跨页内容压缩到同一页。",
        "planned_poem_pages": [job["id"] for job in jobs],
        "planned_book_pages": [page["id"] for page in book_pages],
    }


def poem_by_key(key: str) -> dict[str, Any]:
    for poem in POEMS:
        if poem["key"] == key:
            return poem
    raise KeyError(key)


def build_jobs(profile: dict[str, Any], count: int, poem_key: str) -> list[dict[str, Any]]:
    if count != DEFAULT_COUNT:
        raise ValueError(f"默认批量必须生成 {DEFAULT_COUNT} 个不同教学绘本产物")
    if poem_key == "auto":
        selected_products = AUTO_PRODUCTS
    else:
        selected_poems = [p for p in POEMS if p["key"] == poem_key]
        if not selected_poems:
            valid = ", ".join(["auto", *[p["key"] for p in POEMS]])
            raise ValueError(f"未知古诗: {poem_key}; 可选: {valid}")
        poem = selected_poems[0]
        selected_products = [
            {
                "poem_key": poem_key,
                "title": f"{poem['title']}第{index + 1}个识字页",
                "focus": [poem["focus"][index % len(poem["focus"])], *poem["focus"][:5]],
                "page_type": PAGE_TYPES[index % len(PAGE_TYPES)],
            }
            for index in range(DEFAULT_COUNT)
        ]
    if not selected_products:
        valid = ", ".join(["auto", *[p["key"] for p in POEMS]])
        raise ValueError(f"未知古诗: {poem_key}; 可选: {valid}")
    jobs = []
    for index, product in enumerate(selected_products[:count], start=1):
        poem = poem_by_key(product["poem_key"])
        page_type = product["page_type"]
        focus_chars = product["focus"]
        job_id = f"{index:02d}-{poem['key']}-final-page"
        jobs.append({
            "id": job_id,
            "product_number": index,
            "product_title": product["title"],
            "page_type": page_type,
            "provider": "codex-app",
            "final_image_only": True,
            "print_size": "A4 portrait",
            "target_age": poem["age"],
            "child": {
                "nickname": profile["nickname"],
                "full_name": profile.get("full_name", ""),
                "age": profile["age"],
                "age_group": profile["age_group"],
            },
            "family_cast": {
                "father": profile["father"],
                "mother": profile["mother"],
                "optional_companions": profile["companions"],
            },
            "poem": poem,
            "required_text": {
                "title": poem["title"],
                "author": poem["author"],
                "original": poem["text"],
                "pinyin": poem["pinyin"],
                "characters": focus_chars,
                "question": poem["question"],
            },
            "image_prompt": build_prompt(profile, poem, page_type, index, product["title"], focus_chars),
            "visual_checklist": [
                "图片本身已经包含完整古诗原文",
                "图片本身已经包含拼音",
                "图片本身已经包含识字卡和标签",
                "拼音在对应诗句上方",
                "图片本身已经包含1-2句儿童化短解析",
                "排版层级清楚、留白充足、适合装订",
                "文字清晰可读，没有明显错字、乱码、漏字",
                "主角是孩子昵称或孩子本人设定",
                "爸爸士林和妈妈徐贞的陪伴逻辑存在",
                "页面适合目标年龄段",
                "竖版A4，可打印装订",
                "画面积极、温暖、安全",
            ],
        })
    return jobs


def audit_jobs(jobs: list[dict[str, Any]]) -> dict[str, Any]:
    failures: list[str] = []
    if len(jobs) != DEFAULT_COUNT:
        failures.append(f"必须生成 {DEFAULT_COUNT} 个产物，当前为 {len(jobs)}")
    if len({job["id"] for job in jobs}) != len(jobs):
        failures.append("任务 id 不唯一")
    if len({job["product_title"] for job in jobs}) != len(jobs):
        failures.append("产物标题不唯一")
    if len({job["required_text"]["characters"][0] for job in jobs}) != len(jobs):
        failures.append("每个产物的首要识字重点必须不同")
    if len({job["poem"]["title"] for job in jobs}) < 5:
        failures.append("默认批量至少覆盖 5 首适合 4-5 岁的古诗")
    for job in jobs:
        prompt = job["image_prompt"]
        required = ["完整写入", "原文", "拼音", "识字卡", "标签", "短解析", "诗词上方", "爸爸士林", "妈妈徐贞", "竖版 A4", "最终成品图片"]
        missing = [term for term in required if term not in prompt]
        if missing:
            failures.append(f"{job['id']} 提示词缺少: {', '.join(missing)}")
        if not job.get("final_image_only"):
            failures.append(f"{job['id']} 必须是纯图片直出")
    return {
        "status": "passed" if not failures else "failed",
        "actual_count": len(jobs),
        "unique_poems": len({job["poem"]["title"] for job in jobs}),
        "failures": failures,
    }


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def cmd_plan(args: argparse.Namespace) -> int:
    # 计划阶段只生成任务清单、提示词和人工核验模板，不把未生成的图片冒充成品。
    profile = read_profile(Path(args.profile))
    jobs = build_jobs(profile, args.count, args.poem)
    book_pages = build_book_pages(profile, jobs)
    all_image_jobs = [book_pages[0], *jobs, book_pages[1], book_pages[2]]
    batch_generation_mode = build_batch_generation_mode(jobs, book_pages)
    print_book_structure = build_print_book_structure(jobs, book_pages, batch_generation_mode)
    audit = audit_jobs(jobs)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "skill": "child-poem-literacy-imagegen",
        "provider": "codex-app",
        "mode": "pure_final_image_generation",
        "expected_products": DEFAULT_COUNT,
        "expected_book_pages": len(book_pages),
        "expected_total_images": len(all_image_jobs),
        "rule": "Codex App 直接生成包含完整诗词、拼音、识字卡、标签和亲子互动文字的最终图片；不做二次排版和后期叠字。",
        "batch_generation_mode": batch_generation_mode,
        "page_order": print_book_structure["page_order"],
        "print_book_structure": print_book_structure,
        "print_production_notes": [
            "每页单独成页，不把跨页内容压缩到同一页。",
            "重要文字距离裁切边至少8-10mm。",
            "专业印刷建议四周预留3mm出血。",
            "封面和封底可使用更厚纸张。",
            "不生成真实二维码，只保留二维码占位区。",
            "不出现虚假出版信息、ISBN、出版社、地址、电话。",
        ],
        "plan_audit": audit,
        "book_pages": book_pages,
        "jobs": jobs,
    }
    write_json(out_dir / "manifest.json", manifest)
    (out_dir / "codex-app-prompts.jsonl").write_text(
        "\n".join(json.dumps(job, ensure_ascii=False) for job in all_image_jobs) + "\n",
        encoding="utf-8",
    )
    write_json(out_dir / "image-map.template.json", {job["id"]: "" for job in all_image_jobs})
    write_json(out_dir / "visual-check-template.json", {
        job["id"]: {
            "image_path": "",
            "visual_status": "pending",
            "notes": "",
            "checklist": job["visual_checklist"],
        }
        for job in all_image_jobs
    })
    result = {
        "status": "planned" if audit["status"] == "passed" else "failed",
        "out_dir": str(out_dir.resolve()),
        "products": len(jobs),
        "book_pages": len(book_pages),
        "total_image_prompts": len(all_image_jobs),
        "batch_generation_mode": batch_generation_mode,
        "prompts": str((out_dir / "codex-app-prompts.jsonl").resolve()),
        "manifest": str((out_dir / "manifest.json").resolve()),
        "visual_check_template": str((out_dir / "visual-check-template.json").resolve()),
        "plan_audit": audit,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if audit["status"] == "passed" else 2


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def detect_image_type(path: Path) -> str | None:
    header = path.read_bytes()[:16]
    if header.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if header.startswith(b"\xff\xd8\xff"):
        return "jpeg"
    if header.startswith((b"GIF87a", b"GIF89a")):
        return "gif"
    if header.startswith(b"RIFF") and header[8:12] == b"WEBP":
        return "webp"
    if header.startswith(b"BM"):
        return "bmp"
    return None


def verify_image(path_text: str) -> dict[str, Any]:
    if not path_text:
        return {"path": path_text, "exists": False, "usable": False, "reason": "missing path"}
    path = Path(path_text)
    exists = path.exists()
    size = path.stat().st_size if exists else 0
    kind = detect_image_type(path) if exists and size > 0 else None
    usable = exists and size > 0 and kind in {"png", "jpeg", "gif", "webp", "bmp"}
    return {
        "path": str(path),
        "exists": exists,
        "size_bytes": size,
        "detected_type": kind,
        "usable": usable,
        "reason": "ok" if usable else "not found or not recognized as an image",
    }


def cmd_verify(args: argparse.Namespace) -> int:
    # 核验阶段同时检查图片是否存在、是否重复，以及人工目检是否已通过。
    manifest = load_json(Path(args.manifest))
    image_map = load_json(Path(args.image_map))
    visual_check = load_json(Path(args.visual_check)) if args.visual_check else {}
    all_image_jobs = [*manifest.get("book_pages", []), *manifest["jobs"]]
    results = []
    paths = []
    for job in all_image_jobs:
        image_result = verify_image(str(image_map.get(job["id"], "")))
        paths.append(image_result.get("path", ""))
        visual = visual_check.get(job["id"], {})
        results.append({
            "id": job["id"],
            "product_title": job["product_title"],
            "image": image_result,
            "visual_status": visual.get("visual_status", "not_checked"),
            "visual_notes": visual.get("notes", ""),
        })
    nonempty = [p for p in paths if p]
    duplicate_paths = sorted({p for p in nonempty if nonempty.count(p) > 1})
    expected_images = len(all_image_jobs)
    image_ok = len(nonempty) == expected_images and not duplicate_paths and all(r["image"]["usable"] for r in results)
    visual_ok = bool(visual_check) and all(r["visual_status"] == "passed" for r in results)
    status = "passed" if image_ok and visual_ok else "failed"
    report = {
        "status": status,
        "checked_at": datetime.now().isoformat(timespec="seconds"),
        "expected_products": DEFAULT_COUNT,
        "expected_total_images": expected_images,
        "verified_images": sum(1 for r in results if r["image"]["usable"]),
        "unique_image_paths": len(set(nonempty)),
        "duplicate_paths": duplicate_paths,
        "visual_check_required": True,
        "visual_check_passed": visual_ok,
        "results": results,
    }
    out = Path(args.out) if args.out else Path(args.image_map).with_name("image-verification-report.json")
    write_json(out, report)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if status == "passed" else 2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Plan and verify pure Codex App final-image poem literacy batches.")
    sub = parser.add_subparsers(dest="command", required=True)
    plan = sub.add_parser("plan", help="Create 10 pure final-image Codex App prompts")
    plan.add_argument("--profile", default=str(DEFAULT_PROFILE))
    plan.add_argument("--poem", default="auto", choices=["auto", *[p["key"] for p in POEMS]])
    plan.add_argument("--count", type=int, default=DEFAULT_COUNT)
    plan.add_argument("--out-dir", default="output/anan-poem-final-images")
    plan.set_defaults(func=cmd_plan)
    verify = sub.add_parser("verify", help="Verify image paths and visual check records")
    verify.add_argument("--manifest", required=True)
    verify.add_argument("--image-map", required=True)
    verify.add_argument("--visual-check", help="visual-check-template.json after filling statuses")
    verify.add_argument("--out")
    verify.set_defaults(func=cmd_verify)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except Exception as exc:
        print(json.dumps({"status": "error", "message": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
