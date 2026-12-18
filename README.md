# Math Paper Skills

**简体中文** | [English](README.en.md) · [安装](#安装) · [改写对照](math-paper-writing/references/profile-applications.md)

**数学论文写作有两层要求。先写得合乎规范，再设法写得好。**

AI 在润色时只改动几个字，就可能把定理写成证明并不支持的更强结论。即使每个条件都保留了，读者也可能逐行看懂证明，读完却说不出关键构造有什么用。这两类问题需要分开处理。

`math-paper-writing` 可以根据定理和证明笔记起草论文，也可以只审读或修改指定段落。以下规范从第一稿起就适用，无需提供个人样稿。

## 一、数学论文的基本规范

### 数学内容必须经得起核对

| 核对对象 | 基本要求 |
| --- | --- |
| 定义与记号 | 非标准对象先定义再使用。统一符号、定义域和归一化约定，说明常数依赖哪些参数。 |
| 定理与命题 | 写全假设、量词、参数范围和例外情形。区分存在与唯一、必要与充分。摘要、正文和公式中的结论强度一致。 |
| 证明 | 交代关键推理的依据，检查边界情形和隐含假设。证明有缺口时指出缺在哪一步、影响哪些结论。猜想、启发式解释和数值证据各自标明性质。 |
| 文献与归属 | 区分已有结果与本文贡献。引用定理承担证明步骤时，核对原文的假设和约定，在使用处说明为何适用。文献、首创性和最优性主张都要有依据。 |
| 排版与交付 | 遵守目标期刊和作者的格式约定。修改 LaTeX 后核对公式编号、交叉引用和书目，检查受影响的排版。双语稿还要核对两版的数学含义。 |

例如，原稿说“对每个 $T>0$，存在常数 $C_T$ 使估计成立”。改成“存在常数 $C$，使估计对所有 $T>0$ 成立”，就要求同一个常数对所有 $T$ 有效。**要这样改，必须先证明这个一致估计。**

[数学核对细则](math-paper-writing/references/mathematical-integrity.md) · [交付检查](math-paper-writing/references/delivery-checks.md)

### 各部分各有职责

完整研究论文默认遵循以下写法，具体体例以期刊要求和作者约定为准。

- **摘要**简明交代研究对象、具体问题、关键条件和主要结论。证明步骤通常留给正文。
- **引言**讲清问题的来历和意义、已有工作的进展与局限、本文解决了什么。长文还要说明各节如何组织、关键论证在哪里展开。
- **正文**按论证需要分节。定理、命题和引理按全文体例编号，默认不逐条起名。短证明连贯写完，长证明按有独立作用的论证分段。
- **参考文献**要覆盖关键进展与相关应用。写作技能默认要求一篇完整的研究论文至少引用 10 篇与问题实质相关的不同文献。若重要进展仍有遗漏，继续查证。短札或文献确实稀少的题目可以少引。

## 二、合乎规范之后，怎样写得更好

写作质量很难用篇幅、公式数量或单一评分衡量。我们关心的是，**读者合上论文，能否讲清原问题、关键构造，以及这个构造为什么能解决问题？**

熟悉生成函数的读者一眼就能看懂某个乘积公式。初学者可能只需要一句提示，点明每个因子代表哪一种选择。[两种写法的对照](math-paper-writing/references/profile-applications.md)保留了同一段数学，改变了解释出现的顺序。

这也是降低阅读负担的一个办法。把关键动机放在读者需要它的地方，能直接引用的已知结论就核对后引用。哪些地方值得多写，取决于目标读者要自己补出多少推理。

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
