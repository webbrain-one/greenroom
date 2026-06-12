# knowledge · 公共面试知识库

按「行业 × 岗位 × 方向」组织的公共面试知识：高频题、岗位通识、追问模式。与候选人个人数据无关，可以放心公开与贡献。

`industry-brief` skill 生成行业通识时会先查这里：命中的条目作底、增量更新；没有命中就全新调研，并提示把通用部分贡献回来。攒得越全，每个新用户的冷启动越快。

## 目录约定

```
knowledge/
├── README.md
├── roles/<group>.md            # 岗位百科条目：一个分组一个文件（frontmatter kind: function 职能线 / industry 行业线）
└── <industry>-<role>.md        # 深度通识：一个行业×岗位一个文件，如 ai-product-pm.md（工卡里「深读」的目标）
```

## 岗位条目格式（roles/*.md，每岗一个 `##` 区块）

```markdown
## 岗位中文名 · English Name
> 一句话岗位画像。
**职能**：产品            # 仅行业线文件需要：从九个职能分组名里选一个，控制台职能×行业交叉筛选靠它；
                          # 纯内容创作等映射不进九类的岗位可省略（只出现在行业筛选下）
**必考**：…；…；…
**高频题**：…／…／…
**内行**：面试官真正在筛什么、最失分的答法。
**追问链**：「主题」→ ①…②…③…
**深度**：ai-product-pm   # 可选：挂一篇深度通识
```

## 深度通识结构（与 industry-brief 输出一致）

```markdown
---
title: <行业> · <岗位方向>
updated: <date>
contributors: [github-id]
---

## 行业格局
## 岗位画像
## 必须能讲清的概念
## 高频面试话题
## 值得引用的观点（带出处）
```

## 贡献规则

- 只收**与个人无关**的通用知识：行业事实、岗位常识、公开可查的观点（带来源链接）。
- 不收：任何真实候选人的经历、数字、口径；任何公司内部信息。
- 时效敏感的内容（格局、产品状态）写明 `updated` 日期，宁可标注「截至 X 月」。

跨行业通用的题型地图见 [skills/interview-script/references/question-map.md](../skills/interview-script/references/question-map.md)。
