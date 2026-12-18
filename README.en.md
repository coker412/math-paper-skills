# Math Paper Skills

[简体中文](README.md) | **English** · [Install](#installation) · [Revision examples](examples/04-selected-revisions.md)

**Help AI write mathematics that readers can follow and check line by line.**

Give an AI a correct proof and it can still produce a paper that's hard to read. The abstract lists proof steps, yet the introduction never explains why previous results fall short. Two pages of preliminaries leave readers guessing which definitions to remember. They can verify every equation and still struggle to explain what the key construction accomplished.

`math-paper-writing` addresses these problems in a first draft from proof notes or a revision of just the passage you select. You can start without personal writing samples.

## What it helps with

| Common problem in AI drafts | What the writing skill does |
| --- | --- |
| Long abstract, thin introduction | Give the question, conditions and main answer in the abstract. Develop the background, prior results, significance and section guide independently in the introduction, drawing on existing project research. |
| Detailed calculations obscure the argument | Explain the purpose of the key construction where readers need it. Show what the step yields and where it will be used. |
| Extra explanation makes the paper harder to read | Put one-use definitions near their application. Check the hypotheses and cite known results directly, saving space for reasoning the reader needs to reconstruct. |
| A short proof has six sections and every lemma has a name | Divide the paper around distinct arguments, keep short proofs continuous and refer to statements by number by default. |
| Defensive prose, followed by edits that strip away hypotheses | Remove empty disclaimers while preserving assumptions, quantifiers, counterexamples and proof gaps. |

The goal is to **reduce avoidable cognitive load**. A sentence that explains the point of the next ten lines of algebra earns its place. A page of background that makes readers hunt for the argument can go. Let the mathematics and the intended audience determine how much detail to include.

## What you can use

- **Mathematical editing and language review.** One request covers mathematics, structure and prose. When [anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) and [Humanizer](math-paper-writing/references/humanizer-interface.md) are separately installed, the writing skill invokes them in that order to review unnecessary defenses and formulaic prose, then checks the mathematical meaning again.
- **Writing choices from published papers.** The bundled [Writing DNA](math-paper-writing/assets/writing-dna-skill/SKILL.md) workflow comes with five profiles covering 100 works by Tao, Evans, Stanley, Mumford and Milnor. Draw on examples of how an author frames a question, introduces a construction or organizes a long proof.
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
