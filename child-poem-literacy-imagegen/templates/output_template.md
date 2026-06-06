# 《{绘本标题}》

## 基本信息

- 适合年龄：{适合年龄}
- 古诗：{古诗标题}
- 作者：{作者}
- 主角：{孩子昵称}
- 统一画风：{画风}
- 打印规格：{打印规格}
- 推荐下一本：{推荐下一本}

## 古诗原文

{古诗原文}

## 拼音排版要求

每句拼音放在对应诗句上方。图片里要直接呈现“上拼音、下诗句”的结构。

## 简短白话解释

{儿童化解释}

## 孩子专属角色设定

{角色设定}

## 页面顺序 page_order

1. cover_page
2. title_copyright_page
3. story_pages
4. literacy_card_pages
5. parent_child_activity_pages
6. ending_page
7. back_cover_page
8. optional_bonus_page（如需补到更适合装订的页数）

## 批量生成模式 batch_generation_mode

```json
{
  "mode": "anthology_light_batch | full_book_per_poem | anthology_full_book",
  "poem_count": "{古诗数量}",
  "formula": "{页数/图片数计算公式}",
  "expected_image_count": "{预计图片数}",
  "explanation": "{用一句话说明本次到底是轻量合集、每首完整绘本，还是多诗完整合集}"
}
```

规则：用户一次生成多首诗时，必须先明确模式和总图片数；不能把 10 首诗轻量合集的 13 张图说成 10 本完整绘本。

## 扉页 / 版权页 title_copyright_page

```json
{
  "page_type": "title_copyright_page",
  "book_title": "{绘本标题}",
  "series_name": "宝宝古诗识字绘本",
  "child_display_name": "{孩子昵称}",
  "poem_title": "{古诗标题}",
  "based_on": "根据古诗《{古诗标题}》创作",
  "created_for": "为{孩子昵称}创作的专属古诗识字绘本",
  "reading_age": "{适合年龄}+亲子共读",
  "creation_note": "本绘本将古诗意境、儿童识字和亲子共读结合，适合家庭陪伴阅读。",
  "copyright_note": "本册内容仅供家庭亲子阅读、学习和个人打印使用。",
  "privacy_note": "本册默认使用孩子昵称，不包含学校、住址、电话等个人隐私信息。",
  "parent_note": "建议家长陪伴孩子慢慢读、指一指、说一说，不要求一次记住所有内容。",
  "print_notes": "书名居中，信息区简洁排列，下方保留家长手写日期，整页留白充足，适合黑白打印也能阅读。"
}
```

## 分页绘本内容

| 页码 | 页面类型 | 页面文字 | 对应诗句 | 识字重点 | 画面描述 | image_prompt |
|---|---|---|---|---|---|---|
| 1 | cover_page | {封面文字} | - | - | {封面画面} | {封面提示词} |
| 2 | title_copyright_page | {扉页文字} | - | - | {扉页画面} | {扉页提示词} |
| 3-10 | story_page / poem_scene_page | {故事正文} | {对应诗句} | {识字重点} | {故事画面} | {故事页提示词} |
| 11-12 | literacy_card_page | {识字卡正文} | 全诗 | {识字重点} | {识字卡画面} | {识字卡页提示词} |
| 13 | parent_child_activity_page | {亲子互动文字} | 全诗 | {复习字} | {亲子互动画面} | {亲子互动页提示词} |
| 14 | ending_page | {结尾文字} | 全诗 | {复习字} | {结尾画面} | {结尾页提示词} |
| 15 | back_cover_page | {封底文字} | - | {复习字} | {封底画面} | {封底提示词} |
| 16 | bonus_page | {打卡页文字} | - | - | {打卡页画面} | {打卡页提示词} |

## 识字卡片

```json
[
  {
    "character": "月",
    "pinyin": "yuè",
    "simple_meaning": "晚上天上亮亮的月亮",
    "words": ["月亮", "月光"],
    "sentence": "{孩子昵称}看见圆圆的月亮。",
    "memory_image": "月字像一弯月亮挂在天上",
    "interactive_task": "请宝宝在图里找一找月亮。"
  }
]
```

## 亲子互动问题

1. {问题一}
2. {问题二}
3. {问题三}

## 家长陪读建议

{建议}

## 封底页 back_cover_page

```json
{
  "page_type": "back_cover_page",
  "series_name": "宝宝古诗识字绘本",
  "back_cover_title": "下一次，我们再一起走进一首诗",
  "back_cover_copy": "每一首古诗，都是一个小小的世界。和孩子一起读、一起看、一起认字，把美好的句子慢慢留在心里。",
  "this_book_review": "这一册，我们和{孩子昵称}一起走进了《{古诗标题}》的诗意世界。",
  "literacy_summary": "本册认识了：{识字重点列表}。",
  "next_book_hint": "下一本推荐：《{推荐下一本}》",
  "parent_signature_area": "亲子共读日期：____年__月__日  家长签名：________",
  "series_position_placeholder": "第____本古诗识字绘本",
  "optional_qr_placeholder": "二维码预留区：可放朗读音频、电子版或更多绘本入口",
  "image_prompt": "{封底小插图提示词}",
  "print_notes": "上方可放一句温柔文案，中间放小插图，下方放亲子签名/打卡区，可预留二维码区域但不生成真实二维码。"
}
```

## 可选打卡页 optional_bonus_page

```json
{
  "page_type": "bonus_page",
  "bonus_page_title": "我的古诗小打卡",
  "content": "我和家人一起读了这首诗：□ 第1遍 □ 第2遍 □ 第3遍",
  "drawing_area": "请宝宝画一画今天最喜欢的画面。",
  "parent_note_area": "家长记录：__________",
  "print_notes": "作为补页使用，让总页数更适合装订。"
}
```

## 整本打印输出结构 print_book_structure

```json
{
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
    "back_cover_page"
  ],
  "minimum_page_count": 12,
  "recommended_page_count": 16,
  "batch_generation_mode": {
    "mode": "anthology_light_batch",
    "formula": "总图片数 = 诗的数量 + 3",
    "example": "10首诗 = 13张图"
  },
  "bleed_suggestion": "如需专业印刷，建议四周预留3mm出血。",
  "safe_margin_suggestion": "重要文字距离裁切边至少8-10mm。",
  "image_resolution_suggestion": "用于打印的插图建议使用高清图，优先保证人物和文字区域清晰。",
  "font_suggestion": "正文使用圆润、清晰、适合儿童阅读的字体；标题可以更童趣，但不要影响识别。",
  "color_suggestion": "使用柔和低饱和色，避免大面积刺眼高饱和颜色。",
  "paper_suggestion": "家庭打印可用较厚哑光纸；正式装订可用铜版纸、哑粉纸或高白道林纸。",
  "export_notes": "导出 PDF 时建议每页单独成页，不要把跨页内容压缩到同一页。"
}
```

## 打印注意事项 print_production_notes

- 每页单独成页，不把跨页内容压缩到同一页。
- 重要文字距离裁切边至少 8-10mm。
- 专业印刷建议四周预留 3mm 出血。
- 封面和封底可使用更厚纸张。
- 不生成真实二维码，只保留二维码占位区。
- 不出现虚假出版信息、ISBN、出版社、地址、电话。

## Codex App 直出要求

- 每页图片必须是最终成品。
- 完整诗词、拼音、识字卡正文、标签和亲子互动文字必须直接出现在图片中。
- 拼音必须在对应诗句上方。
- 每页要有 1-2 句儿童化短解析。
- 页面排版要有留白和层级，适合打印装订。
- 不做后期叠字，不依赖二次排版补文字。
