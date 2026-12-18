# Math Paper Skills

**简体中文** | [English](README.en.md) · [安装](#安装) · [改写对照](math-paper-writing/references/profile-applications.md)

**让 AI 把数学写成一篇读者能跟得上、也能逐步核查的论文。**

给 AI 一份正确的证明，它仍然可能写出一篇很难读的论文。摘要塞满了证明步骤，引言却没讲清已有结果离目标还有多远。读者看完两页预备知识，仍然不知道哪些定义值得记住。每一行公式都能验算，合上论文却说不出最关键的构造解决了什么问题。

`math-paper-writing` 针对这些问题改进从证明笔记到论文初稿的写作，也可以只修改你指定的段落。无需提供个人样稿。

## 它解决哪些问题

| AI 初稿的常见问题 | 写作技能的处理方式 |
| --- | --- |
| 摘要太长，引言太短 | 摘要交代问题、条件和主要答案。引言独立展开研究背景、已有进展、工作意义和文章安排，利用项目里已有的文献调研补足脉络。 |
| 局部推导很细，全文主线难找 | 在读者需要时说明关键构造的用途，让读者知道这一步得到什么，后面在哪里用。 |
| 越解释越难读 | 把只用一次的定义放到用处附近。核对适用条件后直接引用已有定理，把篇幅留给真正需要展开的推理。 |
| 短证明被切成很多节，每条引理都有名字 | 按论证的独立性分节，短证明保持连贯，默认用编号引用定理和引理。 |
| 反复辩解，润色后又丢了条件 | 删去没有信息量的自我辩护，保留决定结论范围的假设、量词、反例和证明缺口。 |

这些取舍有一个共同目标，**降低读者理解证明时可以避免的认知负荷**。如果一句话能让人看懂接下来十行计算为什么有用，就值得写。如果多一页背景只会让人回头寻找主线，就该删。证明的详略由数学内容和目标读者决定。

## 哪些能力可以直接用

- **数学写作与语言审读。** 一次调用即可处理数学内容、论文结构和语言。另行安装 [anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) 和 [Humanizer](math-paper-writing/references/humanizer-interface.md) 后，写作技能会依次调用两者，检查多余的辩解和生硬的套话，再核对数学含义。
- **学习优秀论文的写作选择。** 内置 [Writing DNA](math-paper-writing/assets/writing-dna-skill/SKILL.md)，提供 Stanley 和 Mumford 两组作者分析，覆盖 40 篇作品。可以针对当前任务参考某位作者怎样提出问题、引出构造或组织长证明。
- **从对照中学习你的偏好。** 可以把 AI 初稿和选定的优秀原文放在一起比较，也可以提供自己的初稿与定稿。哪段背景被前移了？哪一步计算被保留了？一对稿件就能分析一次具体选择，多篇作品可以用来提炼个人写作习惯。[查看公开对照样例](examples/README.md)

## 快速使用

**写论文** · [math-paper-writing](math-paper-writing/SKILL.md)

```text
使用 $math-paper-writing，根据这份定理和证明笔记起草一篇英文论文。
读者是相邻方向的研究生。请利用项目中已有的文献调研。
```

**读论文** · [math-paper-study-guide](math-paper-study-guide/SKILL.md)

```text
使用 $math-paper-study-guide，解释这个证明为什么可以交换极限和积分。
我只熟悉微积分和线性代数，请展开实际用到的条件和计算。
```

## 安装

在 Codex 中输入以下请求，也可以只安装其中一个。

```text
请从 GitHub 仓库 coker412/math-paper-skills 安装
math-paper-writing 和 math-paper-study-guide。
```

也可以克隆仓库，将所需目录放入 `~/.codex/skills/`。若设置了 `CODEX_HOME`，使用其下的 `skills/`。更新前请保留自己的修改。

日常写作与讲解无需 LaTeX。生成中文学习 PDF 需要 XeLaTeX、ctex、AMS 宏包和 Fandol 字体，建议配合 latexmk。完整论文的独立分工需要环境支持和用户授权。

## 个性化写作

```text
使用 $math-paper-writing，对比我修改前后的两份引言。
用原句说明哪些内容被前移、删减或保留，再把其中一项选择用到新稿。
```

[数学写作风格蒸馏](math-paper-writing/references/style-distillation.md)的标准模式使用至少 20 篇完整、去重的作品。也可以明确选择 3 篇起的小样本模式，获得暂定画像。1–2 篇适合局部分析。个人稿件请保留在自己的工作目录。

[作者分析](math-paper-writing/references/field-profiles.md) · [公开样例](examples/README.md) · [工具说明](#可选工具) · [来源与许可](math-paper-writing/references/sources.md)

## 可选工具

在任一技能目录下运行。PDF 提取需要 PyMuPDF，日志检查只用 Python 标准库。

```bash
python scripts/pdf_pages.py /path/to/paper.pdf --cache /path/to/pages.json --pages 3-5
python scripts/check_tex_log.py /path/to/_build/main.log /path/to/_build/main.blg
```

写作审读和编译检查不能替代数学验证。项目采用 [MIT 许可](LICENSE)，第三方材料保留[原始许可](math-paper-writing/licenses/)。
