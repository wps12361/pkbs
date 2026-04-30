# PKBS — Personal Knowledge Base System

> AI 驱动的个人知识库系统——方法论 + 规则 + 模板。让 LLM 替你维护 Wiki。

[English](README_EN.md) | [MIT License](LICENSE)

## 这是什么

PKBS 是一套方法和工作流，不是软件。核心理念来自 Andrej Karpathy 的 LLM Wiki 模式：

> 维护知识库的痛苦不在于阅读或思考，而在于书记工作。LLM 不会厌倦，不会忘记更新交叉引用。Wiki 保持最新，因为维护成本接近于零。

和 RAG 不同：RAG 是每次提问去检索拼凑。PKBS 是编译一次、持续维护——LLM 综合多源理解后写成结构化 Wiki 页面，新材料进来增量更新。

## 包含什么

| 组件 | 说明 |
|------|------|
| 三层架构 | Raw（只读源材料）→ Wiki（LLM 维护）→ Schema（规则） |
| Agent 团队 | 源析官→图谱师→审查官 三角色工作流 |
| Big Idea 七模块体例 | 基于布鲁姆认知分类学的 Wiki 页面标准结构 |
| 双工作流 | 从零创建 + 增量更新 |
| PDF 导入流水线 | PDF → MinerU → LLM 清洗 → Raw 层 |
| Anki 双输出 | Wiki 给人类读，Anki 卡片给插件扫描 |
| 跨书文献索引 | 匹配共引文献，识别领域共识基础 |

## 目录

```
docs/    — 设计文档（系统概览、体例、Agent 工作流、PDF 流水线）
rules/   — 可复用规则（AI 执行规则、Obsidian 语法参考）
templates/ — 模板（概念页、实体页、来源页、综合页、Anki 卡片）
scripts/ — 工具脚本（跨书文献索引）
```

本仓库只含方法论——不含实际知识库内容。内容和方法分离。

## 适合谁

- Obsidian 用户觉得手动维护 Wiki 太耗时
- 读了很多书想融合为结构化知识体系
- 对 LLM 自动维护知识库这个范式感兴趣

## 快速开始

1. 读 `docs/01-系统概览.md`
2. 读 `rules/AI执行规则.md`
3. 读 `docs/03-Agent团队工作流.md`
4. 复制 templates/ 到你的 Obsidian 库
5. 把 rules/ 内容贴到你的项目 CLAUDE.md

## 设计原则

1. 一次一源：对话式消化，LLM 做书记，人做判断
2. 综合理解优于拼接
3. Raw 不可变
4. 先跑通最小闭环
5. 禁止假设，强制交叉校验

## 参考

- [Karpathy LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [Understanding by Design](https://www.ascd.org/books/understanding-by-design-expanded-2nd-edition)
- [Obsidian](https://obsidian.md)
