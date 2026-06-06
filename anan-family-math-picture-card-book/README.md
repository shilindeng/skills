# 安安家庭数学图片卡片书 Skill

这个项目用于生成安安专属的家庭陪伴式数学图片卡片书。它面向幼儿园大班数学启蒙，适合把数字认知、数量比较、10 以内加减法、图形、分类、规律、空间方位和生活数学，做成可打印、可陪玩的成品卡片书。

它不是练习题册，也不是刷题材料。项目重点是让数学内容和家庭场景结合起来，并且把正反面卡片结构、示例、规则和校验方法一起打包好。

## 适合场景

- 给安安生成数学图片卡片。
- 生成 10 以内加减法卡片。
- 生成图形、分类、规律、空间方位卡片。
- 生成亲子数学小游戏。
- 生成可打印 16 页数学小册子。
- 生成家庭成员参与的数学教学内容。
- 直接调用 Codex App 生成最终卡片成品图。

## 不适合场景

- 古诗绘本和识字内容。
- 通用故事创作。
- 非数学主题内容。
- 只做空白插图、不做完整教学卡面的任务。

## 项目结构

- `SKILL.md`：完整使用规则。
- `templates/`：输入模板、卡片模板、打印结构和成品提示词模板。
- `resources/`：分龄、主题、安全、打印和视觉规则。
- `examples/`：示例输入与示例输出。
- `scripts/validate_output.py`：结果校验脚本。
- `tests/test_validate_output.py`：自动化测试。

## 安装方法

1. 把整个 `anan-family-math-picture-card-book` 目录复制到本机 Codex Skill 目录。
2. 保留 `SKILL.md`、`README.md`、`templates/`、`resources/`、`examples/`、`scripts/` 和 `tests/`。
3. 重启或刷新 Codex。
4. 先读 `README.md`，再按 `SKILL.md` 的规则使用。

## 使用方法

1. 从 `templates/child_profile_template.json` 开始填写孩子信息。
2. 根据学习目标查看 `resources/math_topic_map.md` 和 `resources/age_level_rules.md`。
3. 选择 2 到 4 位重点家人，让家人承担陪伴、引导或互动作用。
4. 按 `templates/math_card_template.json` 生成每张卡片的题面、答案、玩法和文字区域。
5. 使用 `final_front_image_prompt` 和 `final_back_image_prompt` 生成卡片正反面成品图。
6. 交付前跑校验脚本，确认结构、图片记录和关键字段没有缺漏。

## 关键输入

- `child_name`：默认安安。
- `math_topic`：本册主题。
- `learning_goal`：本册学习目标。
- `card_count`：默认 8 张。
- `featured_family_members`：重点出现的家人。
- `display_mode`：家庭私印版或公开展示版。
- `image_generation_mode`：默认 `final_card_image`。
- `card_side_mode`：默认 `front_and_back`。
- `include_answer_in_image`：默认 `false`。

## 输出内容

完整结果通常包括：

- 封面页。
- 家庭角色页。
- 数学卡正面与背面。
- 家庭互动页。
- 打卡页。
- 结尾页。
- 封底页。
- 家长引导内容。
- 图片资源记录。
- 打印结构说明。

## 打印页序

默认是 16 页小册子：

1. 封面。
2. 扉页 / 说明页。
3. 送给安安的话。
4. 家庭角色页。
5. 到 12. 数学卡 1 到 8。
13. 家庭互动页。
14. 安安的数学小打卡。
15. 结尾页。
16. 封底。

打印规则见 `templates/print_book_structure_template.json` 和 `resources/printing_guide.md`。

## 校验方法

在项目目录下运行：

```bash
python scripts/validate_output.py examples/output_example.json
pytest tests/test_validate_output.py
```

通过时会输出：

```text
Validation passed.
```

## 使用提醒

- `image_prompt` 只是过程记录，不是最终交付。
- 最终交付应是完整教学卡面，不能是无字插图。
- 家庭私印版可以显示真实姓名，但不能包含学校、住址、电话等隐私。
- 公开展示版应只保留称呼，不展示真实敏感信息。

## 示例文件

- `examples/input_example.json`
- `examples/output_example.json`
- `examples/output_example.md`

示例书名为《安安的小兔子数学卡》，包含 8 张数学卡片、家庭互动页、打卡页、家长指南和打印结构说明。
