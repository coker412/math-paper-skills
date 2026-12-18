# Math Paper Skills

[简体中文](README.md) | **English** · [Install](#installation) · [Abstract comparison](#abstract-comparison)

**A mathematical paper has to meet basic standards. Writing it well takes further judgment.**

A small edit can make a theorem claim more than the proof establishes. Even when every hypothesis survives, a reader may follow the proof line by line and still miss the point of its key construction. These problems call for different kinds of review.

`math-paper-writing` can draft a paper from theorem statements and proof notes or review and revise a passage you select. The following standards apply from the first draft, even without a personal writing sample.

## 1. Basic standards for mathematical papers

### What to check against the mathematics

| Item | Requirements |
| --- | --- |
| Definitions and notation | Define nonstandard objects before use. Keep symbols, domains and normalizations consistent. State which parameters a constant may depend on. |
| Theorems and propositions | Give the hypotheses, quantifiers, parameter ranges and exceptions. Distinguish existence from uniqueness and necessity from sufficiency. Match the strength of claims across the abstract, prose and formulas. |
| Proofs | Justify key inferences and check boundary cases and implicit assumptions. Identify gaps and the conclusions they affect. Distinguish conjectures, heuristics and numerical evidence from proved results. |
| Citations and attribution | Identify prior results and the paper's contribution. When a cited theorem supplies a proof step, check the original hypotheses and conventions and explain why it applies there. Support references and claims of priority or optimality with evidence. |
| Typesetting and delivery | Follow the venue's requirements and the author's conventions. After LaTeX changes, check equation numbers, cross-references, bibliography and affected pages. Check bilingual versions for mathematical agreement. |

Suppose the draft says “For every $T>0$ there is a constant $C_T$ for which the estimate holds.” Changing this to “There is a constant $C$ for which the estimate holds for every $T>0$” requires one constant to work for all $T$. **That edit needs a mathematical justification.**

[Mathematical checks](math-paper-writing/references/mathematical-integrity.md) · [Delivery checks](math-paper-writing/references/delivery-checks.md)

### What each part of a paper should do

These defaults apply to full research papers, subject to author and venue conventions.

- **Abstract.** Identify the objects, precise question, essential conditions and main answer concisely. Proof steps generally belong in the body.
- **Introduction.** Explain how the question arose, why it matters, what earlier results establish and what the paper adds. For a long paper, locate the major arguments in a guide to the sections.
- **Body.** Organize sections around distinct arguments. Follow the paper's numbering scheme without automatically naming every theorem, proposition and lemma. Keep short proofs continuous and divide long proofs where each part has a distinct purpose.
- **References.** Cover the key developments and relevant applications. The skill defaults to at least ten distinct, substantively relevant works across a full research paper. Continue searching if important developments are missing. Short notes and topics with genuinely sparse literature may need fewer.

## 2. What makes the paper easier to read?

Length, formula counts and individual scores capture little of the judgment involved. We ask a reader-centered question. **After closing the paper, can you explain the problem, the key construction and why it works?**

To reduce avoidable cognitive load, put the motivation where readers need it. Cite a known result directly once its applicability is clear. Let the reasoning your audience would otherwise have to reconstruct guide how much to explain.

### Abstract comparison

Both abstracts were drafted independently in Chinese by the same model from the same mathematical notes. The English translations follow.

**Without the skill**

> Given two strings of length $n$, pair the occurrences of each character in the two strings from left to right. Specifically, scan both strings, number the occurrences of each character in order, and map each position in the first string to the position in the second string with the same character and occurrence number. We prove that if each character has the same multiplicity in both strings, then even with repeated characters the minimum number of adjacent swaps needed to transform one string into the other is exactly the inversion count of this permutation. If the multiplicities differ, no sequence of adjacent swaps can transform one string into the other. The proof relies on two observations. Each adjacent swap changes the relative order of only one pair of labels, and uncrossing matched occurrences of the same character cannot increase the inversion count. Sorting by target position attains the lower bound given by the inversion count. The appendix gives an $O(n\log n)$ counting algorithm based on merge sort.

**With `math-paper-writing`**

> Two strings of length $n$ can be transformed into one another by adjacent swaps if and only if each character occurs equally often in both strings. For such strings, match the $k$th occurrence of each character in the first string to its $k$th occurrence in the second. Reading the first string from left to right and listing the corresponding positions in the second gives a permutation. We prove that even with repeated characters, the minimum number of adjacent swaps required is exactly the inversion count of this permutation. A merge-based algorithm computes this count in $O(n\log n)$ time.

## What you can use

- **Mathematical editing and language review.** One request covers mathematics, structure and prose. When [anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) and [Humanizer](math-paper-writing/references/humanizer-interface.md) are separately installed, the writing skill invokes them in that order to review unnecessary defenses and formulaic prose, then checks the mathematical meaning again.
- **Writing choices from published papers.** The bundled [Writing DNA](math-paper-writing/assets/writing-dna-skill/SKILL.md) workflow comes with two profiles covering 40 works by Stanley and Mumford. Draw on examples of how an author frames a question, introduces a construction or organizes a long proof.
- **Your preferences from paired examples.** Compare an AI draft with a published passage you admire, or supply your own first and final drafts. Which background moved forward? Which calculation survived? A single pair can illuminate a particular edit. Several works can reveal recurring preferences. [See public examples](examples/README.md).

## Quick start

**Write a paper** · [math-paper-writing](math-paper-writing/SKILL.md)

```text
Use $math-paper-writing to draft a paper from this theorem and proof notes.
Write for graduate students in a neighboring field. Use the project's existing literature research.
```

**Read a paper** · [math-paper-study-guide](math-paper-study-guide/SKILL.md)

```text
Use $math-paper-study-guide to explain the exchange of limit and integral here.
I know calculus and linear algebra. Work through the conditions and calculation used in this proof.
```

## Installation

Ask Codex to install either or both skills.

```text
Install math-paper-writing and math-paper-study-guide
from the GitHub repository coker412/math-paper-skills.
```

Alternatively, clone this repository and copy the desired directories to `~/.codex/skills/`, or to `skills/` under `CODEX_HOME` if set. Preserve local changes before updating.

Everyday writing and explanations need no LaTeX installation. Chinese study PDFs require XeLaTeX, ctex, AMS packages and Fandol fonts. We recommend latexmk. Independent drafting sessions for a full paper require environment support and user authorization.

## Personalize your writing

```text
Use $math-paper-writing to compare my original and revised introductions.
Show passages that moved, were cut or stayed. Apply one choice to this new draft.
```

The standard [mathematical writing profile](math-paper-writing/references/style-distillation.md) uses at least 20 complete, distinct works. You can explicitly choose a provisional profile from three or more works. One or two works support local analysis. Keep personal manuscripts in your own directory.

[Author profiles](math-paper-writing/references/field-profiles.md) · [Public examples](examples/README.md) · [Tools](#optional-tools) · [Sources and attribution](math-paper-writing/references/sources.md)

## Optional tools

Run these in either skill directory. PDF extraction needs PyMuPDF. Log checks use the Python standard library.

```bash
python scripts/pdf_pages.py /path/to/paper.pdf --cache /path/to/pages.json --pages 3-5
python scripts/check_tex_log.py /path/to/_build/main.log /path/to/_build/main.blg
```

Writing reviews and build checks cannot certify a proof. Released under the [MIT License](LICENSE). Third-party materials retain their [original licenses](math-paper-writing/licenses/).
