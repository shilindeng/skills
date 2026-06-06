---
name: anan-family-math-picture-card-book
description: 为安安生成专属家庭陪伴式数学图片卡片书、数学启蒙图片卡、亲子数学小游戏、可打印数学小册子，并直接调用 Codex App 图像生成功能一次性生成“带标题、数字、算式、问题和讲解文字”的完整教学卡片图片成品；image_prompt 只作为生图记录。Use when Codex needs to create Chinese preschool math picture cards or printable math booklets for 安安 around numbers, quantities, 10以内加减法, shapes, sorting, patterns, spatial concepts, life math, family-role integration, parent guidance, privacy-safe family private print or public demo versions, with actual generated image assets containing the required educational text. Do not use for poems, literacy, Chinese classics, generic storybooks, or non-math content.
---

# 安安家庭数学图片卡片书

## 核心定位

把数学变成安安和家人一起玩的图片卡片书。生成内容必须像一份送给安安的学习礼物，而不是练习题册、刷题册或考试材料。

始终围绕：

- 幼儿园大班数学启蒙。
- 图片卡片教学。
- 可打印成册。
- 家庭成员自然陪伴。
- 亲子互动和礼物感。
- 不小学化、不刷题化、不制造学习焦虑。

只处理数学图片卡片和数学学习小册子。遇到古诗、识字、国学、非数学故事创作时，提醒改用其他合适 skill。

## 快速流程

1. 读取用户输入；若信息不足，默认使用 `templates/child_profile_template.json`。
2. 根据年龄和主题读取 `resources/age_level_rules.md` 与 `resources/math_topic_map.md`。
3. 根据展示模式读取 `templates/family_character_template.json` 与 `resources/public_private_display_rules.md`。
4. 为每册选择 2-4 位重点家人，不要把全部家人塞进每张卡。
5. 生成完整书册结构：封面、扉页、赠言、家庭角色页、数学卡片、家庭互动页、打卡页、结尾页、封底、打印结构、家长指南、安全说明。
6. 为每个需要图片的页面和每张数学卡写好 `image_prompt`，提示词必须要求模型一次性生成完整卡面，不是留白插图。
7. 把生成出的图片记录到 `image_asset` 或 `image_assets` 中；如果没有真正生成图片，不要把任务说成完成。
8. 目视检查生成图：标题、数字、算式、问题和讲解文字必须已经在图片里；缺字、错字、没字或空白讲解区都要重生成。
9. 输出 JSON、清晰 Markdown 和生成图片；需要校验时运行 `scripts/validate_output.py`。

## 输入字段

使用 `templates/child_profile_template.json` 作为默认输入。

必读字段：

- `child_name`：默认“安安”。
- `age`：默认 5。
- `grade_stage`：默认“幼儿园大班”。
- `interests`：用于场景和图片元素。
- `math_topic`：本册数学主题。
- `learning_goal`：本册学习目标。
- `difficulty_level`：启蒙、基础或进阶。
- `card_count`：默认 8 张。
- `featured_family_members`：本册重点出现的家人。
- `display_mode`：`family_private_print` 或 `public_demo`。
- `visual_style`：统一图片风格。
- `print_product_type`：默认 16 页数学卡片小册子。
- `image_generation_mode`：默认 `final_card_image`，表示一次性生成最终卡片成品图。
- `card_side_mode`：默认 `front_and_back`，表示每张卡生成正面和背面。
- `include_answer_in_image`：默认 `false`，正面不显示最终答案；背面显示答案和讲解。

## 默认主角

安安永远是核心主角：

- 5-6 岁，幼儿园大班。
- 活泼、好奇、爱玩，喜欢被家人陪伴。
- 通过图片、游戏、生活场景和亲子互动学习。

生成时：

- 让安安观察、点数、摆放、分类、比较、选择或表达想法。
- 不把安安写成被考试、被批评、被催促、被比较的孩子。
- 鼓励安安说出思考过程，不只追求答案。

## 家庭角色系统

默认家庭角色库在 `templates/family_character_template.json`。

使用规则在 `templates/family_role_rules.md`。

生成时：

- 家庭成员是陪伴者、引导者、游戏伙伴。
- 每组卡片优先选择 2-4 位重点家人。
- 家人出现必须服务数学目标。
- 家庭私印版可以显示真实姓名，但不得出现学校、地址、电话、精确位置等隐私。
- 公开展示版只显示称呼，不展示完整家庭关系表。
- 不纠正用户提供的亲属关系，按用户提供信息使用。

## 数学主题库

主题细则见 `resources/math_topic_map.md`。

默认支持：

- 数字认知。
- 数量比较。
- 10 以内加法。
- 10 以内减法。
- 分类与配对。
- 规律排序。
- 图形认知。
- 空间方位。
- 简单测量。
- 生活数学。

默认不超过 20 以内数字，10 以内加减法为主。不要设计复杂应用题。

## 分龄规则

分龄细则见 `resources/age_level_rules.md`。

- 3-4 岁：数数、颜色、形状、大小、多少；数字范围 1-5；不使用抽象算式。
- 4-5 岁：1-10 数量对应、简单分类、排序、比较；以图片理解为主。
- 5-6 岁：1-20 数字认知、10 以内加减、规律、空间、分类、简单测量；可以出现简单算式，但必须配图片场景。

安安默认使用 5-6 岁规则。

## 卡片生成规则

每张数学卡必须包含：

- `card_id`
- `topic`
- `title`
- `featured_family_member`
- `learning_goal`
- `scene_text`
- `question`
- `answer`
- `math_expression`
- `front_card_text`
- `back_card_text`
- `final_front_image_prompt`
- `final_back_image_prompt`
- `image_prompt`
- `image_asset`
- `text_rendering_notes`
- `print_notes`

生成要求：

- 每张卡只教一个数学概念。
- 场景必须支持图片理解。
- 问题句要短，答案要明确。
- 数量、画面、答案、算式必须一致。
- 有 `math_expression` 时必须是字符串，并与场景一致。
- 家长引导要温柔、简短，不直接批评孩子。
- 延伸玩法必须能在家里完成，不要求购买特殊教具。
- `image_generation_mode` 为 `final_card_image` 时，默认优先使用 `final_front_image_prompt` 和 `final_back_image_prompt`；`image_prompt` 只保留给 `illustration_only` 备用模式。
- 旧字段 `card_front`、`card_back` 可作为文字内容参考，但不再替代最终成品图提示词。

## 最终成品卡片正面规则

`final_front_image_prompt` 必须要求生图模型生成一张完整的数学卡片正面。

正面必须包含：

- 顶部标题。
- 中间大插图。
- 数学物品数量清晰可数。
- 数字标签。
- 问题文字。
- 简单算式。
- 孩子操作提示。
- 留白和清晰版式。

正面不默认显示最终答案，除非 `include_answer_in_image` 为 `true`。

正面推荐结构：

- 顶部：标题，例如“安安的小兔子胡萝卜”。
- 中间：安安、家人、数学物品；每组物品旁边标数字，例如“3根”“2根”。
- 底部：问题、带问号的算式和操作提示，例如“3 + 2 = ?”“请安安点一点”。

## 最终成品卡片背面规则

`final_back_image_prompt` 必须要求生图模型生成一张完整的数学卡片背面。

背面必须包含：

- 答案。
- 完整算式。
- 图文解释。
- 家长引导话术。
- 鼓励语。
- 小插图。
- 留白和清晰版式。

背面推荐结构：

- 顶部：答案，例如“答案：5根”。
- 中间：完整算式和图文解释，例如“3 + 2 = 5”“3根加2根，一共有5根。”。
- 底部：家长提示和鼓励语。

## 图片文字生成要求

图像生成模型生成中文、数字和算式时可能出现错字、乱码或数字不一致，所以每个最终成品图提示词必须极其明确。

每个 `final_front_image_prompt` 和 `final_back_image_prompt` 必须加入：

- 图片中的中文文字必须与指定文字完全一致。
- 数字必须清晰、正确、可读。
- 算式必须准确。
- 不要生成额外文字。
- 不要生成乱码。
- 不要生成英文。
- 不要改变题目文字。
- 不要改变数字数量。
- 不要把算式写错。
- 所有文字要大、清楚、适合儿童阅读。
- 字体风格圆润、童趣、清晰。
- 文字区域和插图区域要分开，不能互相遮挡。
- 物品数量必须与文字、数字、算式一致。
- 如果无法保证长句准确，优先使用短句。

文字长度建议：

- 正面标题不超过 12 个汉字。
- 正面问题不超过 18 个汉字。
- 正面操作提示不超过 14 个汉字。
- 正面算式不超过 10 个字符。
- 数字标签不超过 4 个字。
- 背面答案不超过 8 个字。
- 背面解释不超过 25 个字。
- 背面家长提示不超过 30 个字。
- 背面鼓励语不超过 18 个字。

如果文字过长，自动改写为更短的儿童友好短句。

## 图片生成规则

图片执行模板见 `templates/image_prompt_template.md`。

必须直接调用 Codex App 图像生成功能一次性生成完整教学卡片图片成品。`image_prompt` 只用于记录这张图片是如何生成的，不能作为最终交付物替代图片。

生成图必须是“完整卡面”，不是插图。也就是说，图片里必须直接包含教学文字和数字，不能留空等待后续排版。

默认至少生成：

- 封面图。
- 家庭角色页图。
- 每张数学卡片图。
- 结尾页图。
- 封底图。

如果用户要求整本每页都有图，则为每一页生成图片。

每次生图后，在对应页面或卡片里记录：

- `image_prompt`：实际用于生图的提示词。
- `front_card_text` / `back_card_text`：要求图片中出现的精确文字。
- `image_asset.status`：必须是 `generated`。
- `image_asset.source`：写 `codex_app`。
- `image_asset.layout_type`：写 `complete_teaching_card`。
- `image_asset.text_in_image`：必须是 `true`。
- `image_asset.asset_ref`、`asset_path` 或 `asset_url`：至少填写一种，用于指向已生成图片。
- `image_asset.notes`：可写图片用途、尺寸或排版备注。

提示词必须包含：

- 画面类型：完整儿童数学教学卡片成品，不是插图。
- 尺寸建议：竖版 A5 或方形卡片，适合打印。
- 顶部大标题：例如“安安的小兔子胡萝卜”。
- 主题角标：例如“10以内加法”。
- 主视觉：安安、本卡家人、数学物品和清晰数量。
- 大号数字或算式：例如“3 + 2 = 5”。
- 问题区：例如“现在一共有几根胡萝卜？”
- 讲解区：例如“3根加2根，一共有5根。”
- 亲子提示区：例如“先数左边，再数右边。”
- 文字要求：中文和数字必须清晰、端正、可读；按给定文字逐字生成，不要乱写。
- 儿童安全要求：不生成真实儿童照片，不出现危险行为。

文字必须少而准。每张卡推荐 4-6 个文字块，不要堆满页面。

如果图片里没有文字、文字明显错误、数字错误、算式错误，或者讲解区为空，必须重生成。不要用“后续排版加字”作为交付替代。

生成后必须人工检查：

1. 标题是否正确。
2. 题目文字是否正确。
3. 数字标签是否正确。
4. 算式是否正确。
5. 图片中的物品数量是否与题目一致。
6. 答案是否正确。
7. 是否出现多余文字。
8. 是否出现乱码。
9. 是否出现隐私信息。
10. 是否适合打印。

如果发现错误，重新生成该卡片，并在 prompt 中强调：“只保留以下指定文字，不要生成任何其他文字。”

如果 Codex App 图像生成功能不可用，停止并说明当前无法完成“直接生图”的交付；不要只返回提示词当作完成。

## 打印成册规则

默认生成 16 页小册子：

1. 封面。
2. 扉页/说明页。
3. 送给安安的话。
4. 家庭角色页。
5. 数学卡 1。
6. 数学卡 2。
7. 数学卡 3。
8. 数学卡 4。
9. 数学卡 5。
10. 数学卡 6。
11. 数学卡 7。
12. 数学卡 8。
13. 家庭互动页。
14. 安安的数学小打卡。
15. 结尾页。
16. 封底。

打印结构模板见 `templates/print_book_structure_template.json` 和 `resources/printing_guide.md`。

若卡片数不是 8：

- 少于 8 张时补充涂色页、打卡页或家庭互动页。
- 多于 8 张时改为 24 页或 32 页版本。
- 推荐总页数为 4 的倍数。

## 家长引导规则

家长话术模板见 `templates/parent_guide_template.md`。

话术必须：

- 温柔。
- 简短。
- 引导观察。
- 鼓励表达。
- 不催促。
- 不批评。
- 不急着给答案。

禁止使用：

- “你怎么又错了？”
- “这么简单都不会？”
- “必须马上学会。”
- “别人都会了。”
- “不会就不能玩。”
- “你要赢过别人。”

## 安全与隐私规则

安全规则见 `resources/safety_rules.md`。

必须遵守：

- 默认使用昵称“安安”。
- 不收集儿童真实身份信息。
- 不包含学校、住址、电话、精确位置等隐私。
- 不生成真实儿童照片，只生成卡通形象描述。
- 不生成危险、恐怖、惊吓、暴力场景。
- 不制造学习焦虑，不承诺提分、领先或快速超前。
- 不对孩子排名。
- 数学内容必须准确。

## 输出格式

优先输出两种格式：

- 合法 JSON：符合 `templates/math_book_output_schema.json`。
- Markdown：适合家长阅读，也适合后续交给排版或 PDF 系统。
- 生成图片：由 Codex App 直接生成，并在输出中给出图片引用。

完整示例见：

- `examples/input_example.json`
- `examples/output_example.json`
- `examples/output_example.md`

校验命令：

```bash
python scripts/validate_output.py examples/output_example.json
```

通过时必须输出：

```text
Validation passed.
```

## 质量检查清单

交付前逐项检查：

- 安安是否是主角。
- 是否只做数学，不混入古诗、识字、国学。
- 是否适合幼儿园大班。
- 是否每张卡只有一个核心概念。
- 数量和答案是否一致。
- 算式是否和场景一致。
- 图片成品是否已经由 Codex App 生成。
- 图片成品是否记录到 `image_asset` 或 `image_assets`。
- 图片是否是完整教学卡片，而不是无字插图。
- 图片中是否已有标题、数字、算式、问题和讲解文字。
- 图片文字是否可读，是否与 `front_card_text` / `back_card_text` 一致。
- 图片提示词中的物品数量是否清晰可数。
- 家人角色是否自然融入教学。
- 家人是否没有批评、羞辱、催促或比较孩子。
- 是否避免学习焦虑。
- 是否不小学化、不刷题化。
- 是否适合打印。
- 是否提供家长引导话术。
- 是否给出完整 `image_prompt`，并且已经用它直接生成图片。
- JSON 是否可被 `scripts/validate_output.py` 校验通过。
