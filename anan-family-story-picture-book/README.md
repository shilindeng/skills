# 安安家庭故事绘本 Skill

这个项目用于生成安安专属的家庭陪伴式儿童故事绘本。它适合把睡前故事、情绪表达、成长主题和家庭互动做成真正可读、可打印、可留存的绘本成品。

它不是练习册，也不是只吐出几段提示词的半成品工具。这里的目标是产出完整故事结构、页面规则、示例和校验方式，方便直接装进 Codex 使用。

## 适合场景

- 给安安生成睡前故事绘本。
- 生成围绕勇敢、分享、礼貌、情绪表达等主题的家庭故事。
- 生成可打印的礼物绘本。
- 生成单本绘本或一组故事系列。
- 生成要求“每页直接带中文文字和插图”的整页成品图。

## 不适合场景

- 古诗识字内容。
- 数学卡片和数学练习。
- 通用成人故事或纯提示词规划。
- 只想做后期排版、不打算真实出图的任务。

## 项目结构

- `SKILL.md`：完整规则入口。
- `templates/`：孩子信息、故事结构、页面模板、成品页提示词模板。
- `resources/`：分龄规则、主题库、家庭角色规则、打印和安全要求。
- `examples/`：单本与批量示例输入输出。
- `scripts/validate_output.py`：输出结果校验脚本。
- `tests/test_validate_output.py`：校验脚本测试。

## 安装方法

1. 把整个 `anan-family-story-picture-book` 目录复制到本机 Codex Skill 目录。
2. 确认目录内保留 `SKILL.md`、`templates/`、`resources/`、`examples/` 和 `scripts/`。
3. 重启或刷新 Codex。
4. 在 Codex 中调用这个 Skill 前，先读一遍 `SKILL.md` 里的生成规则。

## 使用方法

1. 先按 `templates/child_profile_template.json` 补齐孩子信息和故事目标。
2. 根据题材去看 `resources/story_theme_map.md`，根据年龄去看 `resources/age_level_rules.md`。
3. 选定 2 到 4 位重点家人，按 `resources/family_plot_integration_rules.md` 安排每位家人的作用。
4. 先写完整故事，再生成封面、正文、结尾、封底等页面结构。
5. 如果目标是整页成品图，使用对应的 `final_*_image_prompt_template.md` 生成每页最终图。
6. 交付前运行校验脚本，确认 JSON 结构、页面字段和图片资源记录都完整。

## 关键输入

- `child_name`：默认安安。
- `story_theme`：故事主题。
- `story_goal`：这本书想带给孩子的感受或成长体验。
- `virtue_focus`：自然呈现的品质主题。
- `novelty_seed`：故事新鲜感来源。
- `page_count`：正文页数。
- `featured_family_members`：重点出现的家人。
- `display_mode`：家庭私印版或公开展示版。
- `image_generation_mode`：纯插图模式或整页成品图模式。

## 交付内容

一个完整结果通常包含：

- 封面页。
- 扉页 / 版权页。
- 赠言页。
- 家庭角色页。
- 正文故事页。
- 结尾页。
- 封底页。
- 家长阅读指南。
- 打印结构说明。
- 图片资源记录。

## 校验方法

在项目目录下运行：

```bash
python scripts/validate_output.py examples/output_example_single.json
python scripts/validate_output.py examples/output_example_batch.json
pytest tests/test_validate_output.py
```

如果要校验真实生成的图片资源，可运行：

```bash
python scripts/validate_output.py --require-generated-assets path/to/real_output.json
```

通过时会输出：

```text
Validation passed.
```

## 使用提醒

- 如果要求的是最终绘本成品页，就不能只交插图或提示词。
- 家庭私印版可以使用真实称呼或姓名，但不能带学校、住址、电话等隐私。
- 公开展示版应改成更安全的称呼展示方式。
- 页面文字要短、清楚，适合亲子共读和打印。
