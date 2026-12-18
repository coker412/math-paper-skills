# Math Paper Skills

**简体中文** | [English](README.en.md)

[安装](#安装) · [使用示例](#怎么用) · [改写对照](examples/04-selected-revisions.md) · [可读性测试](TESTING.md#readability)

**你读过这样的证明吗？每一步都能验算，合上论文，却讲不出作者为什么要这么做。**

`math-paper-writing` 把一个问题放到了起草的第一步。**读者走到这里，已经知道什么，还缺哪条线索？**

## 同一个计算，两种开头

下面是同一篇短文的两版引言。短文要证明 $x^n(1-x)$ 在 $[0,1]$ 上一致趋于零。

**原稿**

> 本文给出如下估计。

**改稿**

> 在右端点，$x^n$ 始终等于 1，当然不可能在整个区间上一致趋于零。乘上 $1-x$，端点处的问题解决了。**可紧挨着端点的地方呢？**
>
> 随着 $n$ 增大，乘积的最大值点确实在向右端点移动。但在最大值点，因子 $1-x$ 已经小到了 $1/(n+1)$。

现在看到求导，你就知道自己在找什么了。找到最大值点，看看它离 1 有多远。这个距离就是那里的 $1-x$，也给出了整个乘积的上界。

[这份练习的原稿](tests/writing-quality.md#structural-revision-input)其实写了不少解释。求导、分解、检查端点、代回，步骤全挤在摘要里。我们把摘要缩成一句话，把真正让人想往下读的问题放回[引言](tests/writing-quality.md#structural-revision-output)。证明照常计算。

**这就是我们理解的降低认知负荷。** 有时读者缺一句话，有时他已经读了两页，却还在猜哪些定义待会儿要用。判断一句解释值不值得写，先看它能替读者省去哪一次猜测、回翻或推导。

## 怎么让 AI 学会这种取舍

### 先让它写，再给它看好论文

读到一篇漂亮的论文，很容易说“这个引言写得好”。要把这种判断变成下一篇论文也能用的方法，我们在开发时做了一个对照。

1. **遮住原文。** 只给模型问题、数学结果和可用的证明材料，保存它第一次写出的版本。
2. **打开原文。** 找到两位作者面对同一个选择的地方。谁先提出问题？谁在计算前说出了构造的用途？谁把一个已知结果重新证了一遍？
3. **换题再试。** 固定新题的数学材料，让独立作者分别用裸模型和写作指导起草，看看读者能否从新稿里复述出关键思路。

有一次，我们拿[一篇图上热方程论文](https://arxiv.org/abs/1903.02411v2)做摘要练习。原文抓住了两个函数空间的维数关系。模型写出了更精确的系数，却在主结果后又加了增长率定义和附录中的计数。我们**保留了模型给出的精确系数，把定义和计数留在正文**。

你也可以用自己的初稿和定稿做[同样的对照](#writing-dna从论文中学习写作方法)。一对稿件就能研究一次具体修改。想找出跨论文反复出现的选择，可以用内置的 [Writing DNA](math-paper-writing/assets/writing-dna-skill/SKILL.md)。仓库也提供 Tao、Evans、Stanley、Mumford 和 Milnor 的五组分析，共覆盖 100 篇作品。

### 为什么让没读过正文的人写引言

一个人刚写完几十页证明，最清楚的是引理之间的依赖。可第一次打开论文的读者，往往还在问，已有的定理究竟差在哪里？

所以在完整论文初稿中，我们让[三个独立会话](math-paper-writing/references/exposition-and-structure.md#introduction)分工。**正文作者**从证明材料出发。**调研者**先找项目里已有的文献记录，再补查问题的来历、进展与用途。**引言作者**拿到数学事实、章节安排和文献证据，看不到正文措辞、旧引言和此前的修改意见。最后由协调者核对各节、合稿并写摘要。这个流程需要环境支持和用户授权。

### 把文章合上，听读者怎么讲

评读时，我们会让 AI 读者分段阅读，只带着自己选取的少量笔记继续，最后模拟给一位没看过论文的同行讲一遍。要是读者记住了所有引理的名字，却说不出那个构造解决了什么问题，我们就回到构造第一次出现的地方检查。

我们还借鉴了 [ProofRank](https://matharena.ai/proofrank/) 的匿名配对评审，把**思路能否跟上**和**符号计算是否费力**分开看。一次长证明测试里，两位评审都觉得技能稿的思路更好跟，也都觉得裸模型稿算起来更轻松。

这条反馈改变了写作指导。比如在[谱估计的例子](tests/writing-quality.md#e28-research-variant--selecting-proof-detail)里，我们建议在加权求和前点明要抵消哪些项，同时把整段已知谱底公式的推导换成经核对的引用。关键计算仍留给读者逐步检查。

三项短稿测试中，两位 AI 读者对整篇文章都偏向技能稿，抽出证明单独评时却全部打平。[实验记录](TESTING.md#readability)也保留了这些结果。真人读起来是否更轻松，仍需直接测量。

## 用在你的论文上

| Skill | 解决什么问题 | 入口 |
| --- | --- | --- |
| `math-paper-writing` | 起草、改写和检查数学论文；处理中英文一致性；从论文中蒸馏可复用的写作方法 | [使用说明](math-paper-writing/SKILL.md) |
| `math-paper-study-guide` | 解释难懂的证明步骤；按读者基础展开计算；制作整篇论文的学习 PDF 与可编辑源文件 | [使用说明](math-paper-study-guide/SKILL.md) |

```text
使用 $math-paper-writing，根据这份定理和证明笔记起草一篇英文论文。
读者是相邻方向的研究生。请利用项目里已有的文献调研。
```

**只需调用一次。** 写作 skill 负责起草和组织论证，保留假设、量词、适用域、证明缺口和作者已经确定的记号。默认按论证需要分节，定理按编号引用，不给每个引理另起名字。另行安装的 [anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) 和 [Humanizer](math-paper-writing/references/humanizer-interface.md) 可用时，接着依次检查多余的辩解和生硬的套话。最后再核对数学含义。比如“对每个固定的 T”可能正是估计成立的范围，不能当成语气保守删掉。

## 安装

在 Codex 中使用内置的 skill installer，可以直接提出：

```text
请从 GitHub 仓库 coker412/math-paper-skills 安装这两个 skill：
math-paper-writing
math-paper-study-guide
```

也可以克隆本仓库，把需要的 skill 文件夹放到 `~/.codex/skills/`。若设置了 `CODEX_HOME`，使用其下的 `skills/`。已有同名文件夹时，先比较本地修改再更新。两个文件夹可以单独安装；支持 `SKILL.md` 的其他工具可按各自的安装方式导入。

```bash
git clone https://github.com/coker412/math-paper-skills.git
```

日常解释与改写不需要 LaTeX。生成学习 PDF 需要 XeLaTeX、ctex、AMS 宏包和 Fandol 字体，建议配合 latexmk。缺少编译环境时，skill 应保留可编辑源并明确 PDF 尚未生成。

## 可选小工具

两个 skill 均自带以下两个工具，可以单独安装使用。在对应 skill 目录运行：

```bash
python scripts/pdf_pages.py /path/to/paper.pdf --cache /path/to/reading/pages.json
python scripts/pdf_pages.py /path/to/paper.pdf --cache /path/to/reading/pages.json --find "Proposition 2.1"
python scripts/pdf_pages.py /path/to/paper.pdf --cache /path/to/reading/pages.json --pages 3-5
python scripts/check_tex_log.py /path/to/_build/main.log /path/to/_build/main.blg
```

PDF 工具首次提取需要该 Python 环境安装 PyMuPDF；缓存绑定原 PDF 的 SHA-256，源文件变化后重新提取。默认只输出页数等索引，指定页码时完整输出对应页；`--pages all` 可读全部。优先复用已有带页码文本。空白提取不代表空白原页，需要另看 PDF 或 OCR；搜索也不能替代全文阅读。

日志工具只用 Python 标准库，不重新封装编译器。只传实际存在且属于本次构建的日志；问题总数完整，默认每类显示前三处，`--examples` 可调整。退出码 0/1/2 分别表示未匹配到问题、发现问题、输入不可读或为空。它不证明 PDF 已重新生成，也不判断数学正确性。两个工具不调用模型 API；减少的是临时代码和无关输出，尚未测量端到端 token 节省。

## 看实际样例

写作评测先检查数学内容是否改变，再比较组织、解释、可用性与语言；更短不自动意味着更好。[开发测试](tests/writing-quality.md)保留了改写和不改的案例，尚不代表人工读者验证。

[公开样例](examples/README.md)：先看从十六组试写中筛出的[六组改写对照](examples/04-selected-revisions.md)，包含原段完整中译、英文改写与信息保留说明；另有摘要和证明概览的取舍讨论、Hessian 正定性的学习讲解。均取材于 OpenAI 公开稿件，附固定原文定位。

## 怎么用

**修改论文，但保持数学内容和作者已确定的选择：**

```text
使用 $math-paper-writing 修改这段引言。
保留所有假设、记号、结论和已确认的摘要。
让辅助构造的用途更清楚，并给我说明具体改了什么。
```

**读懂一个步骤：**

```text
使用 $math-paper-study-guide 解释这里为什么能交换极限与积分。
我只熟悉微积分和线性代数。请展开实际用到的条件和计算，
只在对话里解释，不生成文件。
```

**学习整篇论文：**

```text
使用 $math-paper-study-guide，为这篇完整论文制作中文学习 PDF
和可编辑源。先解释准确问题与主结果，再展开证明的关键依赖和计算。
如果源文有缺口，请指出，不要替作者默默补上。
```

## Writing DNA：从论文中学习写作方法

写作 skill 内置[原版 Writing DNA](math-paper-writing/assets/writing-dna-skill/SKILL.md)及其英文流程、中英文模板和原版引用的清理 skill，并保留固定版本与许可。数学蒸馏直接触发原版 `writing-dna-skill`，入口只增加一段数学适配链接；随后应用[数学适配](math-paper-writing/references/style-distillation.md)；无需另装蒸馏插件，普通改稿不加载整套蒸馏材料。数学适配保留数学条件、符号和证明状态，并支持用户明确选择的小样本模式，不把原版的风格相似度目标当作已经测得的分数。

- **标准模式：至少 20 篇完整、去重的作品，生成五份分析文档。**
- **也支持用户主动选择的 3 篇以上小样本模式**，输出暂定画像；1–2 篇可以做局部分析。
- 修订版、译本和同一论文的不同章节不增加作品数。合著和相关系列分别注明。
- 可以分析自己喜欢的最终稿，也可以比较修改前后的稿件；私人材料应留在自己的工作目录。

```text
使用 $writing-dna-skill，为这位数学作者做标准 Writing DNA 蒸馏，
并读取随包的数学适配说明。
收集至少20篇相关的完整作品，列出篇目、版本和证据页码，
分析重复选择和相反例子，输出五份报告。不要用小样本替代本次要求。
```

只有一对初稿和定稿时，可以直接做局部比较。

```text
使用 $math-paper-writing 对比我修改前后的两份引言。
找出我把哪些背景前移了，哪些解释删掉了，哪些数学条件坚持保留。
用原句说明，再试着把其中一项选择用到这份新稿上。
```

### 五个可选作者包

| 作者 | 本次选样覆盖 | 训练作品 | 报告 |
| --- | --- | ---: | ---: |
| [Tao](math-paper-writing/references/profile-tao.md) | 跨领域：PDE、几何、组合、数论等 | 20 | 5 |
| [Evans](math-paper-writing/references/profile-evans.md) | 非线性 PDE、变分方法 | 20 | 5 |
| [Stanley](math-paper-writing/references/profile-stanley.md) | 枚举与代数组合 | 20 | 5 |
| [Mumford](math-paper-writing/references/profile-mumford.md) | 经典代数几何 | 20 | 5 |
| [Milnor](math-paper-writing/references/profile-milnor.md) | 经典微分几何与几何拓扑 | 20 | 5 |

每包包含 `language-dna.md`、`structure-patterns.md`、`cognitive-framework.md`、`visual-style-guide.md` 和 `Writing-DNA.md`。结构报告列出全部来源、作者、日期、结构分析和阅读页码。选样含明确标注的研究短文、综述或研究通信，合计100篇，并非同质的期刊研究长文。Evans、Stanley、Mumford、Milnor各有一篇早期对照文章，不计入20篇；Tao没有预留未读的测试文章。Tao包含18篇研究论文或短文、2篇综述，重点是跨领域的改写与证明组织。

这些包提炼的是有出处、带适用条件的写作选择。局部改写只加载相关规则与原文段落；完整画像指导的写作按说明读取五份报告和五篇匹配的完整来源。普通改稿不必加载所有包。[详细范围与方法](math-paper-writing/references/field-profiles.md)。另有 [Tao 跨领域方法速览](math-paper-writing/references/author-models.md)。

## 集成与边界

`lieflat-less-ai-tone` 是原版 Writing DNA 附带的成稿清理 skill：只改规则清单命中的表达，保留未命中的文字和文章框架。它与去防御性写作有部分重叠，但不是同一个工具。它不是普通数学改稿的额外默认步骤，只有需要匹配其明确规则时才使用。

`anti-defensive-writing` 和 Humanizer 是可选安装的辅助 skill；可用时，写作流程默认实际执行反防御性审读，再执行 Humanizer 审读，覆盖本次任务中的正文和证明说明。审读可以保留原文，不等于必须重写，也不要求多轮循环。去掉空泛示弱时仍保留必要条件、反例、未解决步骤和有用说明。未安装且无法读取原始辅助说明时，继续使用本 skill 的基本指导，并如实说明未加载该辅助 skill。

写作 skill 另附 `scripts/read_text.py` 和 `scripts/language_rules.py`：前者按源文件哈希连续读取完整文本片段；后者对已核对版本的辅助 skill 保留规则原文，将纯示范例子留作按需读取，并按稿件语言选择版本。未知版本退回原文读取；两项审读和数学核对仍须执行。局部测试观察到读取成本下降，但不保证整篇论文的固定节省比例。

论文全文通过链接获取，本仓库只分发 skill、原创分析与模板。写作画像不会自动确认数学结论，学习稿完成也不等于读者已经掌握。论文中的假设、量词、证明状态和已有作者决定始终优先。

## 测试与许可

已有检查包括结构与链接、100篇训练来源的去重和文件核验、局部使用回归、脚本测试，以及短稿和隔离长稿的新上下文执行测试。完整例子与按需例子的配对测试中，两组12段输出相同；这不证明长篇质量等同。测试范围、构建环境限制、实际成本和未验证部分见 [TESTING.md](TESTING.md)。尚无人工读者效果验证，也未完成全套独立行为评估。

采用 [MIT License](LICENSE)。Writing DNA 和 anti-defensive-writing 的来源说明与原始许可保留在 [写作 skill 的来源页](math-paper-writing/references/sources.md)和 [附带许可目录](math-paper-writing/licenses/)中。学习 skill 的教学设计依据见其[方法说明](math-paper-study-guide/references/chinese-study-edition-method.md)。
