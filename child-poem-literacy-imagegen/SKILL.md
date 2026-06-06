---
name: child-poem-literacy-imagegen
description: "个性化儿童古诗词识字绘本自动生成 Skill。用于为孩子生成古诗词绘本、识字卡片、亲子共读内容、古诗学习计划、Codex App 最终成品图提示词、可打印绘本/PDF 内容结构和儿童国学启蒙材料。适用触发词包括：安安、安知、儿童古诗、识字卡片、亲子共读、绘本成册、可打印绘本、古诗学习计划、Codex App 生图。"
---

# 个性化儿童古诗词识字绘本

## 一、什么时候使用

当用户想要以下内容时，使用本 Skill：

- 为孩子生成古诗词绘本
- 做儿童识字卡片
- 把孩子写进古诗场景
- 生成亲子共读内容
- 生成可打印绘本或 PDF 内容结构
- 生成古诗学习计划
- 生成儿童国学启蒙内容
- 使用 Codex App 批量生成最终成品图片

## 二、默认工作流

1. 读取用户输入；如果用户没有提供完整信息，优先使用昵称、年龄段、兴趣、喜欢颜色、喜欢动物、指定古诗、页数、画风这些低敏信息。
2. 不强制要求上传孩子照片；默认不收集真实姓名、学校、住址、电话等高敏信息。
3. 根据年龄选择分龄规则，再确定古诗、重点汉字、故事主线、亲子陪读方式和统一画风。
4. 输出完整绘本结构：标题、年龄、古诗原文、白话解释、角色设定、分页表、识字卡、互动问题、陪读建议、整本打印册子结构和打印说明。
5. 为每页生成 Codex App 最终成品图提示词。提示词必须包含主角外貌、服装、场景、动作、情绪、画风、儿童安全要求，以及要直接写入图片的完整文字。
6. 纯依赖 Codex App 生成最终图片成品；完整诗词、拼音、识字卡正文、标签、亲子互动文字都必须直接写在图片里。
7. 不做二次加工、不做后期叠字、不用排版脚本补文字。脚本只负责生成提示词、记录图片路径、检查图片文件和保存人工视觉检查结果。
8. 打印成册时使用 Codex App 直出的竖版 A4 图片，封面、说明页和内页都应是可直接打印的完整图片。

## 三、默认分龄规则

| 年龄 | 页面文字 | 识字重点 | 内容设计 |
|---|---:|---|---|
| 3-4 岁 | 每页不超过 25 字 | 自然、动物、颜色、动作类汉字；每首诗提取 4-6 个汉字 | 先看图，再听读；少文字，大图像 |
| 4-5 岁 | 每页不超过 35 字 | 每首诗提取 6-8 个汉字 | 可以加入简单情节和简单问答 |
| 5-7 岁 | 每页不超过 50 字 | 每首诗提取 8-10 个汉字 | 可以加入诗意解释、情绪表达、朗读、背诵和表达任务 |

如果用户只说“幼儿园”，默认按 4-5 岁处理；如果用户明确要求更低文字量，按更低年龄段降级。

## 四、输出内容结构

每次生成一本古诗绘本时，必须输出：

1. 绘本标题
2. 适合年龄
3. 古诗原文
4. 简短白话解释
5. 孩子专属角色设定
6. 统一画风设定
7. 分页绘本内容
8. 每页最终成品图提示词
9. 识字卡片
10. 亲子互动问题
11. 家长陪读建议
12. 可打印版本说明
13. `title_copyright_page` 扉页 / 版权页
14. `back_cover_page` 封底页
15. `optional_bonus_page` 可选打卡页 / 补页
16. `print_book_structure` 整本打印输出结构
17. `page_order` 统一页面顺序
18. `print_production_notes` 打印生产注意事项
19. `batch_generation_mode` 批量生成模式和页数计算说明

分页内容格式：

| 页码 | 页面类型 | 页面文字 | 对应诗句 | 识字重点 | 画面描述 | image_prompt |
|---|---|---|---|---|---|---|

页面类型只能从以下值中选择：`cover_page`、`title_copyright_page`、`story_page`、`poem_scene_page`、`literacy_card_page`、`literacy_game_page`、`parent_child_activity_page`、`parent_child_reading_page`、`ending_page`、`back_cover_page`、`bonus_page`。

旧页面名兼容映射：`cover` 等同 `cover_page`，`story` 等同 `story_page`，`poem_scene` 等同 `poem_scene_page`，`literacy_game` 等同 `literacy_game_page`，`parent_child_reading` 等同 `parent_child_reading_page`，`ending` 等同 `ending_page`。

## 五、书籍装订页面规则

如果用户要求“打印成册、书籍版、PDF 版、完整绘本”，必须包含全部页面模块：

1. `cover_page`
2. `title_copyright_page`
3. `story_pages`
4. `literacy_card_pages`
5. `parent_child_activity_pages`
6. `ending_page`
7. `back_cover_page`

如果用户要求“只生成正文”，可以省略通用页面，但必须明确说明省略了封面、扉页 / 版权页、结尾页和封底页。

`title_copyright_page` 用于放在封面之后、正文之前。字段必须包含：

```json
{
  "page_type": "title_copyright_page",
  "book_title": "安安和月亮的悄悄话",
  "series_name": "宝宝古诗识字绘本",
  "child_display_name": "安安",
  "poem_title": "静夜思",
  "based_on": "根据唐诗《静夜思》创作",
  "created_for": "为安安创作的专属古诗识字绘本",
  "reading_age": "适合4岁+亲子共读",
  "creation_note": "本绘本将古诗意境、儿童识字和亲子共读结合，适合家庭陪伴阅读。",
  "copyright_note": "本册内容仅供家庭亲子阅读、学习和个人打印使用。",
  "privacy_note": "本册默认使用孩子昵称，不包含学校、住址、电话等个人隐私信息。",
  "parent_note": "建议家长陪伴孩子慢慢读、指一指、说一说，不要求一次记住所有内容。",
  "print_notes": "书名居中，信息区简洁排列，下方保留家长手写日期，整页留白充足，适合黑白打印也能阅读。"
}
```

扉页 / 版权页规则：

- 语言正式但温暖。
- 不写复杂法律条款。
- 不出现“出版发行”“ISBN”“正式出版物”等表述，除非用户明确有出版资质。
- 不默认写真实作者、出版社、地址、电话。
- 不收集或展示儿童敏感信息。
- 可以保留“家长手写日期”区域。
- 可以保留“第几本古诗绘本”区域。

`back_cover_page` 用于整本册子的最后一页。字段必须包含：

```json
{
  "page_type": "back_cover_page",
  "series_name": "宝宝古诗识字绘本",
  "back_cover_title": "下一次，我们再一起走进一首诗",
  "back_cover_copy": "每一首古诗，都是一个小小的世界。和孩子一起读、一起看、一起认字，把美好的句子慢慢留在心里。",
  "this_book_review": "这一册，我们和安安一起走进了《静夜思》的月亮世界。",
  "literacy_summary": "本册认识了：月、光、头、乡、床、思。",
  "next_book_hint": "下一本推荐：《春晓》",
  "parent_signature_area": "亲子共读日期：____年__月__日  家长签名：________",
  "series_position_placeholder": "第____本古诗识字绘本",
  "optional_qr_placeholder": "二维码预留区：可放朗读音频、电子版或更多绘本入口",
  "image_prompt": "",
  "print_notes": "上方放一句温柔文案，中间放小插图，下方放亲子签名/打卡区，可预留二维码区域但不生成真实二维码。"
}
```

封底页规则：

- 语气温柔、留有余韵。
- 不直接催促购买。
- 不对孩子说“让爸爸妈妈买下一本”。
- 下一本推荐只能作为阅读建议，不做强营销。
- 可以有系列感，但不要商业化太重。
- `image_prompt` 要适合作为封底小插图，不要比封面更抢眼。
- 封底图适合简洁、留白、安静。
- 可以预留二维码占位符，但不要生成真实二维码。

封底 `image_prompt` 必须包含：孩子主角的简化背影或侧影、与本册古诗呼应的元素、安静温暖的结束感、儿童绘本统一画风、大面积留白、适合印刷封底。

`print_book_structure` 必须包含：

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
  "bleed_suggestion": "如需专业印刷，建议四周预留3mm出血。",
  "safe_margin_suggestion": "重要文字距离裁切边至少8-10mm。",
  "image_resolution_suggestion": "用于打印的插图建议使用高清图，优先保证人物和文字区域清晰。",
  "font_suggestion": "正文使用圆润、清晰、适合儿童阅读的字体；标题可以更童趣，但不要影响识别。",
  "color_suggestion": "使用柔和低饱和色，避免大面积刺眼高饱和颜色。",
  "paper_suggestion": "家庭打印可用较厚哑光纸；正式装订可用铜版纸、哑粉纸或高白道林纸。",
  "export_notes": "导出 PDF 时建议每页单独成页，不要把跨页内容压缩到同一页。"
}
```

8 页故事绘本正文默认建议组成 15 页：封面 1 页、扉页 / 版权页 1 页、故事页 8 页、识字卡页 2 页、亲子互动页 1 页、结尾页 1 页、封底页 1 页。为方便装订，可以增加 1 页 `bonus_page`，补到 16 页。

`optional_bonus_page` 设计：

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

## 六、批量生成模式和页数规则

当用户一次要求生成 10 首、20 首或多首不重复古诗词绘本时，必须先确定 `batch_generation_mode`，并在开始出图前写清楚总页数 / 图片数。不能把“10 首诗”默认理解成“10 本完整绘本”，也不能把“轻量合集”误说成“完整绘本”。

如果用户没有明确说明模式，必须先询问或明确默认采用哪一种：

1. `anthology_light_batch`：合集轻量版。适合先试风格、快速做一本薄册。每首诗 1 张教学页，另加扉页 / 版权页、封底页、可选打卡页。计算公式：`总图片数 = 诗的数量 + 3`。例如 10 首诗 = 13 张图，20 首诗 = 23 张图。
2. `full_book_per_poem`：每首诗一本完整绘本。每首诗默认 15 页，加打卡补页为 16 页。计算公式：`总图片数 = 诗的数量 × 15`，如启用补页则为 `诗的数量 × 16`。例如 10 首诗 = 150 或 160 张图，20 首诗 = 300 或 320 张图。
3. `anthology_full_book`：一本多诗完整合集。全书共用封面、扉页 / 版权页、结尾页、封底页和可选打卡页；每首诗包含故事页、识字卡页和亲子互动页。默认每首诗 11 页，公共页面 5 页。计算公式：`总图片数 = 诗的数量 × 11 + 5`。例如 10 首诗 = 115 张图，20 首诗 = 225 张图。

每次批量输出必须包含：

```json
{
  "batch_generation_mode": {
    "mode": "anthology_light_batch",
    "poem_count": 10,
    "formula": "总图片数 = 诗的数量 + 3",
    "expected_image_count": 13,
    "explanation": "10首诗合集轻量版：每首诗1张教学页，另加扉页/版权页、封底页、打卡补页。"
  }
}
```

## 七、生成规则

严格遵守：

- 主角必须是孩子本人或孩子昵称。
- 安安专属任务默认使用：主人公安安，可在封面或署名处使用大名安知。
- 家庭陪读主线默认包含：爸爸士林、妈妈徐贞陪安安学习古诗和识字。
- 可选陪伴角色：堂哥子辰、小哥琪琪、表哥航航、表姐雨涵；只在画面不拥挤、故事需要时加入。
- 故事必须积极、温暖、安全。
- 古诗解释要准确，但表达必须儿童化。
- 不要硬编历史背景，除非用户给了明确来源。
- 不要加入恐怖、暴力、成人、危险行为内容。
- 不要让孩子独自去危险地点。
- 不要制造学习焦虑。
- 不要说“保证会背”“快速识字”“必然提升成绩”。
- 不要强制上传孩子照片。
- 默认使用昵称，不收集真实姓名、学校、住址等敏感信息。
- 最终成品图提示词要保持角色一致。
- 每页 `image_prompt` 必须包含：主角外貌、服装、场景、动作、情绪、画风、儿童安全要求。

## 八、识字卡规则

每个识字卡必须包含：

```json
{
  "character": "月",
  "pinyin": "yuè",
  "simple_meaning": "晚上天上亮亮的月亮",
  "words": ["月亮", "月光"],
  "sentence": "小米看见圆圆的月亮。",
  "memory_image": "月字像一弯月亮挂在天上",
  "interactive_task": "请宝宝在图里找一找月亮。"
}
```

要求：

- 解释必须适合儿童。
- 组词必须常见。
- 句子要结合孩子元素。
- 不要使用生僻解释。
- 不要输出错误拼音。

## 九、推荐古诗

| 古诗 | 适合年龄 | 推荐识字字 | 推荐绘本场景 | 推荐互动问题 |
|---|---|---|---|---|
| 咏鹅 | 3-5 岁 | 鹅、白、水、红、歌、掌 | 池塘、小鹅、绿水、红掌 | 小鹅的脚在哪里？ |
| 春晓 | 4-6 岁 | 春、鸟、花、雨、声、晓 | 春天早晨、花草、小鸟、细雨 | 你听见小鸟叫了吗？ |
| 静夜思 | 4-7 岁 | 月、光、头、乡、明、夜 | 月光小窗、安静房间、亲子陪读 | 月光从哪里照进来？ |
| 画 | 4-6 岁 | 画、山、水、花、鸟、色 | 孩子讲解一幅山水花鸟画 | 哪些东西在画里不会动？ |
| 悯农 | 5-7 岁 | 米、田、汗、粒、农、辛 | 稻田、农人、米粒、餐桌感谢 | 米饭从哪里来？ |
| 登鹳雀楼 | 5-7 岁 | 山、日、河、海、楼、目 | 登高看山河、安全观景台 | 站高以后看到了什么？ |
| 池上 | 4-6 岁 | 池、莲、叶、小、船、采 | 小船、莲叶、池塘 | 小船走过哪里？ |
| 小池 | 4-6 岁 | 荷、池、水、树、蜓、尖 | 小池、荷尖、蜻蜓 | 蜻蜓停在哪里？ |
| 江雪 | 6-7 岁 | 雪、江、舟、翁、寒、独 | 雪天远景、安静江面 | 这首诗为什么很安静？ |
| 风 | 4-6 岁 | 风、叶、花、竹、江、浪 | 树叶、花、竹子、水波 | 看不见的风藏在哪里？ |

## 十、视觉风格规则

支持以下风格：

- 温馨水彩儿童绘本
- 柔和国风插画
- 卡通启蒙风
- 手绘蜡笔风
- 纸艺拼贴风
- 睡前故事风

不要直接写“宫崎骏风格”“迪士尼风格”等受保护风格名称。如果用户要求类似风格，改写为：“温暖、柔和、自然、充满童趣的动画电影感儿童插画”。

## 十一、安全规则

详细安全规则见 `resources/safety_rules.md`。必须遵守：

- 默认使用昵称。
- 不强制上传孩子照片。
- 不输出学校、住址、电话等信息。
- 不生成危险行为引导、恐怖惊吓内容或过度营销内容。
- 所有付费和购买提示只面向家长，不面向孩子。

## 十二、Codex App 生图规则

- 生图只使用 Codex App，除非用户明确改用其他工具。
- 先生成 `image_prompt`，再逐张调用 Codex App。
- 每张图必须是最终成品图片，图片内直接包含完整诗词、拼音、识字卡、标签和亲子互动文字。
- 拼音必须放在对应诗词文字上方，形成“上拼音、下诗句”的亲子朗读结构。
- 页面必须包含一段 1-2 句的儿童化短解析，帮助孩子理解画面和诗意。
- 排版要像可装订的绘本页，不要把文字挤满：标题、主画面、诗词拼音、识字卡、短解析、亲子互动要层级清楚、留白充足。
- 每张图生成后都要记录本地图片路径，并确认文件真实存在、可打开、未复用。
- 文字准确性不能只靠脚本判断，必须视觉检查最终图片有没有错字、乱码、漏字、拼音错误或标签错位。
- 如果 Codex App 不可用，必须说明“结构和提示词已完成，但图片未真实生成”。

## 十三、资源文件

- `templates/input_template.json`：家长输入模板。
- `templates/output_template.md`：输出结构模板。
- `templates/poem_book_output_schema.json`：完整绘本册子 JSON 输出 schema。
- `examples/input_example.json`：安安《静夜思》示例输入。
- `examples/output_example.md`：完整示例输出。
- `examples/output_example.json`：完整示例 JSON 输出。
- `resources/safety_rules.md`：儿童隐私和内容安全规则。
- `scripts/make_batch.py`：批量规划 Codex App 直出成品图提示词，并验收图片路径和人工视觉检查结果。
- `scripts/validate_skill_package.py`：检查 Skill 包结构、示例、模板和安全规则。

## 十四、常用命令

```powershell
python C:\Users\dsl\.codex\skills\child-poem-literacy-imagegen\scripts\validate_skill_package.py C:\Users\dsl\.codex\skills\child-poem-literacy-imagegen
python C:\Users\dsl\.codex\skills\child-poem-literacy-imagegen\scripts\make_batch.py plan --count 10 --out-dir output\anan-poem-final-images
python C:\Users\dsl\.codex\skills\child-poem-literacy-imagegen\scripts\make_batch.py verify --manifest output\anan-poem-final-images\manifest.json --image-map output\anan-poem-final-images\image-map.json --visual-check output\anan-poem-final-images\visual-check-template.json
```
