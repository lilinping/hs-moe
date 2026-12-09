# HS-MoE v4.5 发布指南

[English](publishing_guide.en.md) · [项目首页](../README.md) · [报告索引](../report/v4.5/index.md) · [版本变更](../CHANGELOG.md) · [发布说明](../RELEASE_NOTES.md)

HS-MoE v4.5 发布内容包括研究报告源稿和 PDF、分阶段实验规约、运行数据契约与示例。历史 v4.4 源稿和 PDF 随包保留。对外介绍应明确项目目前处于研究与实验设计阶段，报告中的参数估算、预注册建议门槛和外部实证均需注明来源。

v4.5.1 发布包包含研究增补和证据复核。增补实验待执行。主报告沿用 v4.5 引用。[GitHub v4.5.1](https://github.com/lilinping/hs-moe/releases/tag/v4.5.1) · [v4.5](https://github.com/lilinping/hs-moe/releases/tag/v4.5)

## 本地预检

1. 清点实际文件，并对照 v4.4 清单复核历史报告、许可、双语首页、发布说明、引用元数据、数据契约与示例、双语 S0 清单、发布指南和双语 issue 模板。对名称带 ` (2)` 的文件逐项核对内容，确认内容重复且获得授权后再删除。
2. 分别用 `jsonschema` 检查 v4.4、v4.5 的 Schema 及对应示例。核对 v4.5 数据契约与报告第 13 页，并保留验证旧记录的入口。
3. 检查全部 Markdown 相对链接和锚点，包含中英首页互链、报告、Schema、S0 清单和 issue 模板。逐字节比对两版报告、历史数据契约及已公开的双语 S0 清单。
4. 逐条访问五篇 arXiv 引用原页，记录可访问性、原题名以及与实际 README 的对应关系。任何差异交由维护者确认。新增文献另记出处、适用范围、反证和实现版本。[证据复核](../report/v4.5/supplement/evidence.md)
5. 扫描作者、组织与远程地址、模型及 tokenizer revision、DOI 和其他占位内容。实验示例应注明用途。正式署名、仓库地址和运行 revision 使用已确认的真实值。DOI 未分配时保持「待生成」状态。

## 确认版本与推送

1. 由维护者确认正式发布版本和标签、公开署名、GitHub 远程地址以及提交、打标签、推送和创建 Release 的授权。
2. 在 [CITATION.cff](../CITATION.cff) 核对公开署名、版本、日期及已确认的仓库地址。为 GitHub Release 复核 [英文发布说明](../RELEASE_NOTES.md) 并校验 CFF 格式。
3. 检查当前仓库状态及现有标签。确认版本和权限后提交已验收文件，为该提交打对应标签并推送至已确认的远程仓库。
4. 在 GitHub 创建对应标签的 Release，使用已核对的发布说明。核实 Release 页面、标签目标提交和版本文件可访问后，记录实际地址。

## Zenodo 归档与引用

Zenodo 与 GitHub 仓库的首次绑定由维护者手动完成。启用后，后续 GitHub Release 可触发自动归档。对于已经发布的 v4.5，先查是否已有对应记录。如需单独归档，由维护者在 Zenodo 手动存入现有报告，并记录已发布的 GitHub Release 地址。核对归档文件、作者和版本后，用已分配的版本 DOI 更新双语首页、BibTeX 及对应的 CFF 元数据。引用整个项目可使用经确认的概念 DOI。
[GitHub 官方绑定指南](https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content) · [Zenodo 仓库开关](https://zenodo.org/account/settings/github/)

## 复验与传播

- 从 [中文 S0 清单](S0_checklist.md) 或 [英文 S0 清单](S0_checklist.en.md) 开始。CPU 预检为 0 GPU·h，S0 先导与资格的上限为 6 GPU·h，二者的交付见清单。
- 用 [中文](../.github/ISSUE_TEMPLATE/criteria_regression.md) 或 [英文](../.github/ISSUE_TEMPLATE/criteria_regression.en.md) 模板记录结果，注明 v4.5、所测锚点、配对或重复单元及适用的验收阶段，并报告失败、缺失和边界条件。
- arXiv 投稿和社区传播由维护者按需开展。对外分享可附已可访问的仓库、发布页和已分配的 DOI。
