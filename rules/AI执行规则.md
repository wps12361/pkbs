# AI 执行规则

> Schema 定义：Frontmatter、命名、标签、Anki 规范。

## Frontmatter 规范（5 字段）

```yaml
---
title: 页面标题
date created: YYYY-MM-DD HH:MM:SS
date modified: YYYY-MM-DD HH:MM:SS
学科类别: 领域名
sources:
  - 《来源A》第X章
---
```

## 命名规则

- 文件名：权威术语名（中文优先）
- Wikilink 与文件名一致
- 权威译名参照领域内公认标准文献

## 标签体系（三级）

一级知识性质：事实/概念/程序/元认知
二级学科领域：按知识域定义
三级应用场景：咨询/测评/教育/研究/实践

## 页面类型

| 类型 | 目录 | 用途 |
|------|------|------|
| 概念页 | concepts/ | 理论、模型 |
| 实体页 | entities/ | 人名、书名 |
| 综合页 | synthesis/ | 对比分析 |
| 来源页 | sources/ | 文档摘要 |

## Anki 规范

- 独立 Anki/ 目录
- 每文件 8-12 张卡：事实(2-3) + 概念(3-4) + 对比(2-3) + 应用(1-2)
- graph-excluded: true
- TARGET DECK: 系统名::概念名
- START/END 块格式
