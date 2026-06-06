# Skills

这是一个面向 Codex 的个人 Skill 仓库，当前收录了 3 个独立项目，分别用于儿童故事绘本、数学图片卡片书和古诗词识字绘本的生成。

这三个项目都强调一件事：不是只给提示词，而是要把完整结构、示例、校验脚本和使用说明一起交付，方便直接安装、继续维护和公开展示。

## 项目列表

| 项目目录 | 主要用途 | 适合场景 |
| --- | --- | --- |
| `anan-family-story-picture-book` | 生成家庭陪伴式儿童故事绘本 | 睡前故事、情绪表达、家庭冒险、打印成册 |
| `anan-family-math-picture-card-book` | 生成家庭陪伴式数学图片卡片书 | 数字认知、10 以内加减法、规律分类、亲子数学游戏 |
| `child-poem-literacy-imagegen` | 生成儿童古诗词识字绘本 | 古诗启蒙、识字卡、亲子共读、整页成图输出 |

## 共同特点

- 都提供 `SKILL.md`，可直接作为 Codex Skill 入口说明。
- 都提供模板、示例、资源规则和脚本，方便继续迭代。
- 都强调儿童安全、隐私约束和家庭陪伴语境。
- 都把“最终成品”定义得很清楚，不接受只给空提示词、不做真实结果校验的交付方式。

## 仓库结构

```text
skills/
├─ anan-family-story-picture-book/
├─ anan-family-math-picture-card-book/
└─ child-poem-literacy-imagegen/
```

每个项目目录通常包含这些内容：

- `SKILL.md`：Skill 的主说明和执行规则。
- `README.md`：面向 GitHub 读者的项目介绍、安装和使用方法。
- `templates/`：输入模板、输出结构和页面模板。
- `examples/`：示例输入与示例输出。
- `resources/` 或 `references/`：规则库、题材库、安全约束、辅助资料。
- `scripts/`：校验脚本或批量规划脚本。
- `tests/`：自动化测试。

## 安装到 Codex

1. 克隆这个仓库。
2. 选择你要使用的项目目录。
3. 把该目录复制到本机 Codex Skill 目录，例如 `C:\Users\<你的用户名>\.codex\skills\`。
4. 重启或刷新 Codex，让新 Skill 被重新发现。
5. 进入项目目录先读 `README.md`，再看 `SKILL.md`。

## 使用建议

1. 先看项目的适用场景，确认没有用错 Skill。
2. 先填模板，再读示例，不要跳过输入结构。
3. 如果项目要求真实图片成品，就把图片生成和人工检查都做完。
4. 交付前先跑脚本校验，不要只看文档表面是否齐全。

## 本地校验

可分别进入各项目目录运行：

```bash
python scripts/validate_output.py examples/output_example_single.json
python scripts/validate_output.py examples/output_example_batch.json
python scripts/validate_output.py examples/output_example.json
python scripts/validate_skill_package.py .
pytest
```

不同项目支持的命令不完全一样，具体以各自 `README.md` 为准。
