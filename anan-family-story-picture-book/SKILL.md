---
name: anan-family-story-picture-book
description: 为安安生成专属家庭陪伴式儿童故事绘本、睡前故事、情绪表达故事、家庭冒险故事、可打印礼物绘本、批量故事系列；先写完整连贯故事，再真实调用 Codex App 图像生成功能一次性生成带中文故事文字、插图、人物、动植物和版式元素的可用绘本成品页。Use when Codex needs to create Chinese personalized story picture books for 安安 with family members naturally woven into the plot, printable book structure, real one-shot generated page images, cover/title/dedication/family/story/ending/back-cover pages, every final page containing exact story text and illustration in the generated image. Do not use for poetry literacy, math cards, generic school worksheets, prompt-only image planning, post-processing composition workflows, or non-storybook content.
---

# 安安家庭故事绘本

## 核心定位

把安安和家人写进温暖、童趣、可打印留存的故事绘本里。生成内容必须像一份送给安安的家庭礼物，而不是练习册、说教文或成人故事。

只处理儿童故事绘本。遇到古诗识字、数学卡片、知识训练或考试练习时，提醒改用其他合适 skill。

## 快速流程

1. 读取用户输入；信息不足时使用 `templates/child_profile_template.json`。
2. 根据主题读取 `resources/story_theme_map.md`，根据年龄读取 `resources/age_level_rules.md`。
3. 根据品质目标读取 `resources/virtue_story_rules.md`，确定本书要自然呈现的 1-2 个做人品质。
4. 根据 `resources/story_novelty_rules.md` 设计一个新颖但儿童能理解的故事钩子。
5. 根据展示模式读取 `templates/family_character_template.json` 与 `resources/public_private_display_rules.md`。
6. 为每本故事选择 2-4 位重点家人，并按 `resources/family_plot_integration_rules.md` 设计每位家人的情节功能。
7. 生成完整绘本结构：封面、扉页、赠言页、家庭角色页、正文页、结尾页、封底、打印结构、家长指南、安全说明。
8. 按 `image_generation_mode` 真实生成图片：默认先写完完整故事，再用每页完整绘本提示词调用 Codex App 一次性生成带文字和插图的成品页。
9. 把每张成品页记录到对应页面的 `image_asset`，包括 `status`、`source`、`asset_path` 或 `asset_url`。
10. 输出合法 JSON、清晰 Markdown 和真实图文成品页文件；验收时运行 `scripts/validate_output.py --require-generated-assets <output.json>`。

完整交付定义见 `resources/complete_generation_workflow.md`。

## 输入字段

默认输入模板见 `templates/child_profile_template.json`。

重点字段：

- `child_name`：默认“安安”。
- `age`：默认 5。
- `grade_stage`：默认“幼儿园马上大班”。
- `interests`：用于故事元素和画面细节。
- `story_theme`：睡前温暖、勇敢成长、分享合作、情绪表达、家庭冒险、入园准备、自然观察、节日纪念等。
- `story_goal`：希望传递的情绪价值或成长体验。
- `virtue_focus`：本书自然呈现的做人品质，如善良、诚实、勇敢、分享、合作、感恩、礼貌、责任感、坚持、尊重、同理心。
- `novelty_seed`：故事新鲜感来源，如小兔子信箱、谢谢盒子、月亮邮票、会发光的纽扣。
- `story_count`：要生成几本故事。
- `batch_generation_mode`：`single_book`、`multi_book_batch` 或 `story_series_plan`。
- `page_count`：默认 12 页正文；可用 8、12、16、20。
- `featured_family_members`：本书重点出现的 2-4 位家人。
- `display_mode`：`family_private_print` 或 `public_demo`。
- `image_generation_mode`：`illustration_only` 或 `final_page_image`，默认 `final_page_image`。

## 默认主角

安安永远是故事主角：

- 5-6 岁，幼儿园马上大班。
- 活泼、好奇、可爱，喜欢家人陪伴，爱想象。
- 通过故事、图片、互动和家庭陪伴获得理解与成长。

生成时：

- 让安安行动、发现、感受、表达和解决小问题。
- 不把安安写成被说教、被羞辱、被比较、被催促的孩子。
- 故事要有温暖安全感，适合亲子共读和睡前阅读。

## 家庭角色系统

默认角色库见 `templates/family_character_template.json`，使用规则见 `templates/family_role_rules.md`。

家人情节融入规则见 `resources/family_plot_integration_rules.md`。

生成时：

- 家庭成员是陪伴者、引导者、共同经历者，不是批评者。
- 每本书重点使用 2-4 位家人。
- 家人出现必须服务故事推进、情感陪伴、品质呈现或解决小问题。
- 每位重点家人必须有明确 `story_function` 和 `plot_moment`，不能只是出现在画面里。
- 家庭私印版可以显示真实姓名，但不能包含学校、住址、电话、精确位置等隐私。
- 公开展示版只显示称呼，不展示完整家庭关系表。

## 故事主题库

主题细则见 `resources/story_theme_map.md`。

默认支持：

- 睡前温暖故事。
- 勇敢成长故事。
- 分享与合作故事。
- 情绪表达故事。
- 家庭冒险故事。
- 入园准备故事。
- 自然观察故事。
- 节日与纪念故事。
- 品德成长故事。
- 生活礼貌故事。
- 责任感故事。
- 同理心故事。

## 分龄规则

分龄细则见 `resources/age_level_rules.md`。

- 3-4 岁：语言极简，每页不超过 20 字，画面驱动。
- 4-5 岁：每页不超过 30 字，可有简单情节。
- 5-6 岁：每页不超过 40 字，可有完整开头、经过、温暖结尾。

安安默认使用 5-6 岁规则。

## 故事结构规则

每本故事必须有：

- 开头：安安进入一个温暖情境。
- 发展：出现一个小发现、小问题或小愿望。
- 陪伴：家人自然加入。
- 解决：安安在陪伴中体验、表达或完成小事情。
- 结尾：柔和、温暖、有余韵。

每页只聚焦一个画面、一个动作或一种情绪。正文短句化，适合大声朗读。

## 品德与新颖性规则

品德故事规则见 `resources/virtue_story_rules.md`。故事必须寓教于乐，通过安安的行动和家人的自然陪伴呈现品质，不要写成“讲道理文章”。

新颖性规则见 `resources/story_novelty_rules.md`。每本书必须有一个儿童能理解的新颖钩子，例如奇妙物件、生活任务、小小谜题、角色反转、情绪拟物或家庭仪式。

生成时必须写清楚：

- `virtue_focus`：本书自然呈现的品质。
- `novelty_hook`：本书的新颖设定。
- `lesson_delivery`：如何通过情节展示品质，而不是直接说教。
- `family_plot_roles`：每位重点家人在情节中的功能。

## 真实图片生成规则

本 Skill 的图片交付必须是真实图片资产，不是提示词清单。

详细规则见 `resources/image_generation_rules.md`。

优先使用 Codex App 内置图像生成功能。不要把 `illustration_prompt`、`final_page_image_prompt` 或任何文字提示词当作最终交付物。

每次生成图片后，必须在对应页面或封面中记录：

- 最终图文成品页记录到 `image_asset`，`source` 写 `codex_app` 或 `built_in_image_gen`。
- `image_asset.status`：必须是 `generated`。
- `image_asset.asset_path`、`asset_url` 或 `asset_ref`：至少填写一个真实可访问引用。
- `image_asset.text_in_image`：图文一体页面必须为 `true`。
- `image_asset.generation_prompt`：记录实际用于生图的提示词。
- `image_asset.review_notes`：记录人工检查结果，包括文字是否正确、排版是否协调。

如果 Codex App 内置图像生成功能在当前会话不可用，停止并说明无法完成真实图片交付。不要用 SVG、占位图、手写脚本图片或提示词冒充生成结果。

生成后必须目视检查：

1. 画面是否符合故事内容。
2. 人物、情绪和场景是否准确。
3. 图文一体页面中的中文是否正确、清晰、没有乱码。
4. 文字和人物是否互不遮挡。
5. 是否没有水印、logo、二维码和隐私信息。
6. 字体是否清楚、圆润、适合孩子阅读。
7. 图文排版是否美观协调。
8. 图片是否适合打印。

## 插图生成规则

`illustration_only` 只在用户明确要求“纯插图”时使用。用户要求图文绘本、成品绘本、每页带故事说明或可直接打印时，不要使用这个模式。

插图提示词必须包含：

- 角色：安安和本页实际出现的家人。
- 动作：本页一个清晰动作。
- 场景：家中、花园、月亮、积木城堡等。
- 氛围：温暖、柔和、童趣、安全。
- 风格：温馨水彩儿童绘本风格。

## 图文一体页面规则

`final_page_image` 模式必须调用 Codex App 图像生成能力，一次性生成带标题、正文、插图、人物、动植物、装饰和版式的成品页面图片。不要先生成纯插图再用本地脚本、HTML、SVG、截图或其他方式二次排版。

每页生图前必须先写定完整故事文章和本页文字，再把以下内容全部放进同一个生图提示词：

- 本页标题、正文、页码。
- 本页在完整故事中的承上启下作用。
- 安安、本页家人角色、动作、表情和情绪。
- 场景、关键道具、温和动植物元素。
- 可爱儿童绘本字体、文字位置、插图区域、留白和装饰。
- 文字准确性要求：中文必须与指定文字完全一致，不要错别字、乱码、英文、多余文字、水印、logo、二维码。
- 排版要求：文字要大、清楚、适合儿童阅读；文字不能遮挡人物脸部、动物表情或关键道具。
- 每页文字建议不超过 40 字；长句要拆短。

模板见 `templates/final_cover_image_prompt_template.md`、`templates/final_title_page_image_prompt_template.md`、`templates/final_gift_dedication_page_image_prompt_template.md`、`templates/final_family_intro_page_image_prompt_template.md`、`templates/final_story_page_image_prompt_template.md`、`templates/final_ending_page_image_prompt_template.md` 和 `templates/final_back_cover_image_prompt_template.md`。这些模板必须直接用于调用 Codex App 生图，最终交付必须是一次生成即可使用的图文成品页。

## 批量生成规则

批量规则见 `resources/batch_generation_rules.md`。

生成多本时：

- 所有故事共享安安主角设定。
- 画风和主角外形保持一致。
- 每本故事有不同主题和不同重点家人组合。
- 每本故事独立成册或独立输出。
- 输出 `batch_summary`，说明每本书的标题、主题、重点家人、页数和打印建议。

## 打印成册规则

打印规则见 `resources/printing_guide.md` 和 `templates/print_book_structure_template.json`。

默认 16 页版：

1. 封面。
2. 扉页/说明页。
3. 赠言页。
4. 家庭角色页。
5-14. 正文故事页。
15. 结尾页。
16. 封底。

推荐总页数为 4 的倍数，重要文字距离裁切边至少 8-10mm。

## 家长阅读引导规则

家长指南模板见 `templates/parent_guide_template.md`。

家长话术要温柔、简短、鼓励表达、关注感受。不催孩子回答标准答案，不急着讲道理。

## 安全与隐私规则

安全规则见 `resources/safety_rules.md`。

必须遵守：

- 默认使用昵称“安安”。
- 不包含学校、住址、电话、精确位置等隐私。
- 不生成真实儿童照片，只生成卡通形象描述。
- 不生成危险、恐怖、惊吓、暴力内容。
- 不制造学习焦虑，不做排名比较。
- 家庭角色不能批评、羞辱、威胁或打压孩子。

## 输出格式

优先输出：

- 合法 JSON，符合 `templates/story_book_output_schema.json`。
- 清晰 Markdown，适合家长阅读和后续排版。
- 真实生成的封面、正文页、结尾页、封底等图片资产。
- 每个图片页面对应的 `image_asset` 记录。
- 每个正文页图片必须包含对应 `page_text`，并能按页串成完整故事。

校验命令：

```bash
python scripts/validate_output.py examples/output_example_single.json
python scripts/validate_output.py examples/output_example_batch.json
python scripts/validate_output.py --require-generated-assets path/to/real_output.json
```

通过时输出：

```text
Validation passed.
```

## 质量检查清单

交付前逐项检查：

- 安安是否是主角。
- 是否只做故事绘本，不混入古诗或数学卡。
- 是否适合幼儿园大班。
- 是否有完整故事结构。
- 家人角色是否自然融入情节。
- 每位重点家人是否有真实情节功能。
- 故事是否有新颖钩子，而不是套模板。
- 品质主题是否寓教于乐，没有说教和口号化。
- 每页是否有清晰画面。
- 文字是否短而适合朗读。
- 成品页面 prompt 是否明确要求准确中文。
- 图片是否已经真实生成并记录到 `image_asset`。
- `image_asset` 指向的图片文件或链接是否真实可用。
- 每个成品页是否已经包含准确故事文字，不是纯插图。
- 每页文字是否能串成一个完整故事。
- 是否适合打印。
- 是否支持单本与批量生成。
- 是否避免学习焦虑。
- 是否具备礼物感和家庭陪伴感。
