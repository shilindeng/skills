# 正文页面模板

每页只表达一个清晰画面和一个清晰动作或情绪。

- page_number：页码。
- page_type：固定为 `story`。
- page_title：可选短标题。
- page_text：适合朗读的短句，5-6 岁默认不超过 40 字。
- scene_description：画面说明，供插图或页面生成使用；应写清安安、家人互动、核心动作和适量动植物童趣元素。
- featured_characters：本页实际出现的人物。
- emotion_tone：本页情绪，如安心、好奇、期待、被安慰。
- illustration_prompt：只生成插图时使用。
- illustration_asset：仅在用户明确要求 `illustration_only` 纯插图模式时使用；图文成品绘本不要依赖这个字段完成。
- final_page_image_prompt：一次性生成图文成品页的完整生图提示词，必须包含文字、插图、人物、动植物、版式、字体和禁止项。
- image_asset：Codex App 一次生成的最终图文成品页记录；图片里必须已经包含 `page_text`，只写提示词、只有插图或二次排版图都不算完成。
- text_rendering_notes：图片中文字的准确呈现要求，包括字体清楚圆润、排版美观、图文协调。
- print_notes：安全边距、留白和装订提示。

`image_asset.status` 必须从 `pending` 更新为 `generated`，`source` 应为 `codex_app` 或 `built_in_image_gen`，并填写真实 `asset_path`、`asset_url` 或 `asset_ref`。`final_page_image` 模式下，必须直接调用 Codex App 一次生成这个最终图片。
