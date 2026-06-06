# 个性化儿童古诗词识字绘本 Skill

这个项目用于为孩子生成古诗词识字绘本、识字卡片、亲子共读内容，以及可直接打印成册的整页成品图结构。它强调的是“整页结果”：封面、正文、识字卡、互动页和封底，都要以最终页面的形式准备好。

它不是普通诗词讲解脚本，也不是只输出提示词的工具。这个项目把输入模板、分页结构、批量规划、校验规则和安全约束都整理成了可复用的 Skill 包。

## 适合场景

- 生成儿童古诗词绘本。
- 生成识字卡片和亲子共读页。
- 生成可打印的古诗启蒙册子。
- 批量规划多首古诗的整页输出。
- 需要 Codex App 直接生成最终页面成品图的任务。

## 不适合场景

- 数学卡片。
- 通用故事绘本。
- 只做后期排版、不给最终页面规则的任务。
- 面向成人文学解读的内容。

## 项目结构

- `SKILL.md`：完整规则入口。
- `templates/`：输入模板、输出模板、整册结构定义。
- `references/`：孩子档案和内容规则。
- `resources/`：安全规则。
- `examples/`：示例输入和示例输出。
- `scripts/make_batch.py`：批量规划和结果核验脚本。
- `scripts/validate_skill_package.py`：Skill 包完整性校验脚本。

## 安装方法

1. 把整个 `child-poem-literacy-imagegen` 目录复制到本机 Codex Skill 目录。
2. 保留 `SKILL.md`、`README.md`、`templates/`、`references/`、`resources/`、`examples/` 和 `scripts/`。
3. 重启或刷新 Codex。
4. 先看 `README.md`，再读 `SKILL.md` 的输出规则。

## 使用方法

1. 用 `templates/input_template.json` 填写孩子昵称、年龄、兴趣、古诗主题和画风。
2. 按 `SKILL.md` 生成标题、原文、解释、分页结构、识字卡和亲子互动内容。
3. 如果是完整绘本，务必同时生成 `print_book_structure`、`page_order` 和 `print_production_notes`。
4. 为封面、正文、识字卡、互动页、结尾和封底准备整页成品图提示词。
5. 使用 Codex App 逐页生成最终图片，保证诗词、拼音、识字卡和互动文字都直接出现在图片里。
6. 交付前运行结构校验和批量核验，确认文件、规则和图片记录都对得上。

## 关键输入

- `child.nickname`：建议使用昵称。
- `child.age`：用于分龄规则。
- `poem.title`：指定古诗。
- `poem.target_characters`：识字重点。
- `book.story_page_count`：正文页数。
- `generation.image_provider`：默认 `codex_app`。
- `batch_generation_mode`：多首诗批量模式。

## 批量模式

一次生成多首诗时，必须先确认模式：

- `anthology_light_batch`：轻量合集。每首诗 1 张教学页，适合快速成册。
- `full_book_per_poem`：每首诗一本完整绘本。
- `anthology_full_book`：多首诗合成一本完整合集。

如果用户只说“生成 10 首诗”，但没有说明模式，就不能直接开做，必须先确定采用哪一种批量方式。

## 常用命令

校验 Skill 包是否完整：

```bash
python scripts/validate_skill_package.py .
```

生成批量规划文件：

```bash
python scripts/make_batch.py plan --count 10 --out-dir output/anan-poem-final-images
```

按图片结果回填后做核验：

```bash
python scripts/make_batch.py verify --manifest output/anan-poem-final-images/manifest.json --image-map output/anan-poem-final-images/image-map.template.json --visual-check output/anan-poem-final-images/visual-check-template.json
```

## 使用提醒

- 照片不是必需项，不要默认要求上传。
- 不建议填写学校、住址、电话、证件号等敏感信息。
- 最终交付不能依赖后期叠字，页面文字应直接生成在图片里。
- 如果是整书输出，封面、扉页、正文、识字卡、互动页、结尾和封底都要有完整规则。

## 示例文件

- `examples/input_example.json`
- `examples/output_example.md`
- `examples/output_example.json`
- `templates/poem_book_output_schema.json`

示例主题是《安安和月亮的悄悄话》，基于《静夜思》，适合 4 岁孩子，包含封面、扉页 / 版权页、8 页故事页、2 页识字卡、1 页亲子互动页、结尾页、封底页、可选打卡页和打印结构说明。
