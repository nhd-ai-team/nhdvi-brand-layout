# NHD 品牌排版技能

这是供 Codex 使用的品牌排版技能包。它把已整理的 NHD 视觉规则、应用场景、参考素材和结构化规格校验放在一起，帮助制作或审阅网页、演示文稿、社交素材、视频尾版与销售文档。

## 使用方式

将整个目录放到 Codex 实际发现的技能位置，然后在对话中要求“使用 nhdvi-brand-layout 检查/设计这份材料”。先提供用途、受众、画布尺寸和最终文件格式。技能会按场景读取 `references/` 中的规则，先给排版方案，再生成或审阅成果，并列出仍需人工确认的项目。

`SKILL.md` 是入口。`references/` 是规则和场景说明，`assets/` 是排版参考素材，`scripts/validate_scene_spec.py` 只校验结构化 JSON 规格。仓库不提供独立的图形编辑器或一键渲染服务。

运行规格检查：

```sh
python3 scripts/validate_scene_spec.py path/to/scene-spec.json
```

检查结果中的 `SPEC_PASS` 只表示已声明的规格通过当前检查。`PASS_WITH_WARNINGS` 表示仍有待确认项目。两种结果都不是成品视觉合规证明，最终画面仍需检查 Logo、文字溢出、对比度、图片处理和素材授权。

## 当前范围

规则源信息见 `references/core-rules.md`。第 07 章装饰图形和部分印刷参数仍待确认，见 `references/known-gaps.md`。Word 模板的改动在独立 PR 中评审，当前主分支尚未包含该流程。使用真实公章需从获准来源取得并经人工确认，本仓库不提供公章图片。

本仓库没有明确的开源许可证。使用或再分发随附字体、Logo 与图片前，应确认相应授权。已有公开 Git 历史中曾包含一张印章图片，移除当前文件不会清除历史版本，需要仓库负责人另行处理。

运行本仓库的校验测试：

```sh
python3 -m unittest discover -s tests -v
```
