# Exposition and structure

These are decision principles, not a universal house style. Adapt them to the paper, audience, field, and target venue. Their source basis and known tensions are recorded in [sources.md](sources.md).

## What a writing improvement must accomplish

Use the following dimensions to compose a first draft and to diagnose a revision, with mathematical fidelity checked against the source results throughout. Assess exposition for the intended reader separately from the novelty or importance of the result; these are not a universal score:

| Dimension | Evidence to look for in the text |
| --- | --- |
| Purpose and emphasis | The problem and mathematical payoff are identifiable; central results have appropriate prominence and context. |
| Organization and continuity | Statements, explanations, and proof phases appear in a usable order; transitions carry an actual mathematical relation. |
| Explanatory depth | Difficult choices and decisive steps receive enough explanation; standard material does not bury them. |
| Precision and usability | Notation is manageable, hypotheses and references are findable, and a reader can check or apply the result. |
| Prose and economy | Sentences have clear subjects and relations, paragraphs develop their point, and length serves the reader. |

These dimensions can conflict. A longer explanation may resolve a genuine obstacle; a shorter version may obscure it. For revisions, name the benefit and cost with locations in both texts; preserve the original when the alternative only sounds different. For first drafts, check whether the artifact actually explains the problem, develops the argument, and supplies its promised content. Word counts, readability formulas, compliance checklists, and model preferences do not establish reader understanding. For structured maintenance tests, see [evaluation-suite.md](evaluation-suite.md).

## From results to a first draft

Build the paper around the mathematical work the reader needs to understand. Use the available results and proofs to make these editorial choices while drafting:

- **Select the focus.** Decide which result answers the paper's main question, how other results contribute, and what mathematical significance the sources actually support. Give the draft a specific title and a coherent purpose; avoid narrating the research chronology.
- **Design the route.** Start from what a reader should be able to retell after one reading. Make the key construction or reduction and its connection to the goal visible before a technical detour. Introduce concepts when the reader can see their use. Keep shared setup together when that saves repeated work.
- **Explain the decisive ideas.** Show how the key construction works and why it gives the needed conclusion. When the calculation itself shows this, let it carry the explanation.
- **Test the architecture in prose.** For substantial work, sketch the key statements and their dependencies, then write the hardest connection before polishing routine material. If that passage reveals a missing input, an awkward detour or an unsuitable lemma boundary, revise the structure and continue. Do not freeze every heading in advance or pause for approval at each ordinary drafting step.
- **Allocate detail by the effort it saves.** For a known result proved in the notes, ask what later arguments actually use. If the cited theorem gives everything needed, cite it in place of the derivation, checking hypotheses, conventions and uniformity. If the paper needs an additional estimate or construction from the proof, supply that part. Retain a proof requested for its own sake or needed for a self-contained account. Keep the next step intelligible to readers who skim the technical details.
- **Complete the requested artifact.** Write complete arguments for the paper’s contributions. Integrate the independently drafted introduction with the body and check the abstract against both. A structural prototype helps when needed, but is an intermediate step. Use an existing style profile selectively from the outset when requested, rather than relying on a final cosmetic pass.

Keep source-supported claims and their status intact throughout. Missing mathematics remains an identified gap; missing exposition is work to complete in the draft. Review the draft for its mathematical content and its effectiveness as a paper, without requiring an earlier prose version to compare against.

## Start with a reader and a central message

Choose a concrete target reader. Estimate what that reader already knows, what must be defined, which examples are familiar, and where the first genuine difficulty occurs.

State the paper's central mathematical contribution in one accurate paragraph before designing the full narrative. If there are too many unrelated messages, narrow the paper or make their relationship explicit.

When turning research notes into an English paper, organize around the strongest supported results and their proof method, not the latest research steps. State the principal theorems and their relationship early; develop the lemmas that prove them, and explain a limitation when it affects the result or its interpretation. An internal draft still needs this paper structure. Keep a concise evidence qualification, but move task numbers, audit history, failed attempts and source-file inventories outside the paper. A counterexample belongs in the narrative when it establishes a stated mathematical limitation. If a project-specific argument is central to a main theorem, include its proof rather than treating the project's own note as an unexplained black box.

Use these questions to diagnose a confusing transition. The answers guide drafting and need not appear in the paper.

- What does the reader know at this point?
- What question or obstruction is now active?
- Why is the next object, lemma, or section appearing here?
- What should the reader retain after this paragraph?

## Organize around mathematical dependencies

Organize at three connected scales. These are drafting decisions, not three mandatory outlines or a quota of headings:

| Scale | Decisions to make |
| --- | --- |
| Whole paper | What question connects the results? Where should the reader meet the main statements, necessary setup, proof mechanisms and consequences? What belongs in the main text or an appendix? |
| Section and proof | What does this part establish, which inputs does it need, and where is its output used? How do construction, estimates, choices and closure fit together? Which technical detour earns a separate lemma? |
| Paragraph and calculation | What is the immediate goal? Why introduce this object or choose this parameter now? What justifies the next displayed relation, and how does it advance the proof? |

Logical dependence and reading order are different. A theorem may be stated before the lemmas proving it, provided its objects are already introduced; the proof must still receive the inputs it uses. When several premises are jointly necessary, retain that conjunction. A dependency diagram helps with branching, but a short argument needs no graph.

Connect the scales: a calculation supplies a proof step, a proof step closes a module, and the module advances a stated result. A list of section titles or lemma numbers does not show these connections. Choose the route for the actual contribution: a classification may start from its invariant, a construction from the object it builds, and an estimate from the quantity it controls. Keep related material together and avoid forcing unrelated results into one slogan.

For a substantial first draft, move from a compact structural prototype to the difficult connections, then complete the body and revisit the global arrangement. New local difficulties can require changes at the larger scales. A clear short argument can be composed directly; the aim is an effective paper, not a separate architecture document.

## Length and section breaks

Honor the requested length and venue limits. For a full paper, compare the abstract, introduction and body together before polishing. Read each opening on its own, then ask what the introduction adds. A long abstract followed by a thin introduction often means the explanation is in the wrong place.

- **Abstract.** Give the setting and main answer with the conditions needed to interpret it. Leave the sequence of lemmas, auxiliary estimates and proof steps to the body. Preserve the force of the answer, including both directions of a criterion and any decisive order of limits. If the theorem immediately follows, try a concise verbal statement before repeating a full display. Keep the formula when it is clearer. If a sentence just announces examples, give the boundary they establish or leave the examples to the text.
- **Introduction.** Allocate space by what the reader would otherwise have to reconstruct. A familiar result, example or analogy can make the central question natural at little cost. Explain the relevant fact and how it suggests the question in this setting. Follow the mathematical development through the closest work to what remains unresolved. Keep the background that does this work when shortening the proof overview. Defer notation and calculations needed only to verify later steps.
- **Body.** Spend space on the argument a reader must reconstruct. When space is tight, cut repeated announcements, routine paraphrases and speculative objections before compressing a difficult inference. If a paper reads like an outline, work out the difficult implications and explain how the main arguments fit together before adding further background. Avoid fixed length ratios.

Read across each proposed break. Keep a section for a distinct part of the argument that a reader may want to find again, such as a construction used by two proofs. If the next paragraph simply continues the same calculation, let it follow directly. A definition used immediately can sit beside its application. A short note can end with its proof. Numbered steps can help readers return to substantial phases of a long proof. Avoid giving every local move a heading, a preview and a recap.

Apply this comparison within the requested scope. For an abstract-only edit, leave the introduction untouched. When shortening, reread the first use of any displaced definition and check that a necessary condition or a genuine negative result has survived.

## Title and abstract

The title should identify the main object, problem, result, or method without promotional language or unsupported priority claims.

An abstract should stand alone and answer:

- What problem is studied, and in what setting?
- What is the main result at its actual evidence level?
- What scope or qualification must accompany the result for this standalone statement to be accurate?

State an established result directly at its supported strength. A precise object class, parameter range or hypothesis often supplies the required scope by itself. For example, “uniformly on every fixed finite interval” can replace a list of time scales left untreated. Keep a proved failure of uniform convergence on the half-line when it is part of the answer. A bound that grows with the interval length alone does not prove such failure.

Mention a method only when needed to identify the contribution or requested by the author. An explicit request for a short setting-and-results abstract takes precedence over a generic problem-method-results pattern; do not add a stock proof-method sentence or reopen an accepted abstract during unrelated edits.

Do not put proof details, undefined notation, or claims absent from the body into the abstract. Prefer a precise modest result to a broad slogan. State the contribution and each necessary qualification once; do not pad an approximate word target by restating the same hypothesis or by commenting on the wording (for example, that the abstract “retains an explicit hypothesis”). If the available content supports a shorter abstract, keep it shorter and put any editing explanation outside the manuscript.

## Introduction

**Independent drafting for a full paper.** The coordinator starts three fresh sessions or agents without inherited history (for example, `fork_turns="none"`). Respect delegation permissions and source restrictions. Give each contributor the agreed scope, audience, conventions and only the inputs needed for that role. Keep scratch work separate. A new prompt in the same conversation or a full-history fork fails this requirement.

1. The body writer develops the arguments from the mathematical sources. Return the precise theorem, notation, section map, key proof ideas and dependencies in a short factual handoff. Leave the introduction and abstract unwritten.
2. The literature researcher independently investigates the question using the project discovery and source checks below. Return evidence with source locations, significance, comparisons, limitations and unresolved points. Do not draft opening prose. This task can run alongside the body.
3. Start the introduction writer in a new context with the mathematical handoff and literature evidence. Exclude the body prose, old introductions, earlier evaluations and the other writers' conversations. The writer can consult allowed original sources. Organize the introduction around the history, significance and state of the problem before explaining the contribution and proof.
4. The coordinator checks and merges the independently written sections, resolves notation, references, attribution and scope against the sources, then writes the abstract. Preserve the introduction's research context during integration. Deliver one coherent paper per requested language.

For an introduction alone, use the available mathematical input without commissioning a body. Preserve the scope of revision, translation and proof-only tasks. If separate contexts are unavailable and the user permits ordinary drafting, retain the literature and reconciliation steps and state that the work shared a context.

**Find existing research first.** Start with the supplied files and the paper's own project. Follow its index or research notes to literature reviews, bibliographies, saved papers and theorem checks. Names such as `references.md`, `*.bib`, `sources/` and `notes/` are examples. Search by the question, equivalent terminology, authors and citation identifiers. In a large collection, follow relevant pointers and read the matching passages and corrections. Stay within the author's access and source restrictions.

**Reuse checked comparisons.** Match each finding to the source version, hypotheses and intended use. Cite the original work. Treat unchecked notes and bibliography entries as leads. Reopen the original when the intended use changes or the evidence is unclear.

**Read for the state of the problem.** Look beyond the bibliography used in the proof. Identify missing context about origins, progress and uses. Follow references and later developments to fill those gaps within the permitted research scope. If only proof notes are available, use the question to start this literature search directly. Look for results on the same question under different assumptions, partial answers in the general setting and related formulations. Check the hypotheses, conclusions and attribution before comparing them. If evidence is limited, describe what it supports and tell the author which comparisons remain unverified. Avoid unsupported priority claims.

**Show why the direction matters.** Look for representative uses, consequences or connections in neighboring fields as well as direct predecessors. Explain what the relevant result makes possible and under which assumptions. Distinguish a use of the general theory from a consequence proved for this paper's setting. A concrete theoretical payoff can suffice when no external application is known.

**Connect the results.** Group contributions by the questions they answer. Explain when one result extends another, when they apply in different settings and what remains beyond each. Include work outside the proof's citations when omitting it would distort the reader's view of the problem. Let the evidence determine the space needed. Then place the new theorem in that account, checking its scope and the key proof idea against the body. Choose a route that explains the question, what the result changes, and how the argument achieves it. Write connected prose; a bibliography tour followed by a list of theorems is not enough. Keep anchors in the existing working context or review notes, not a mandatory new file. Avoid unsupported priority claims.

Give the main result appropriate prominence. If its formal version requires too much setup, introduce a useful special case or a clearly marked informal statement and point to the precise version. Explain significance through what can now be classified, constructed, estimated or deduced. Explain the mechanism by a causal connection in the proof, not a list of method names. An obstruction belongs here when it explains an actual choice or innovation.

**Read back the delivered prose.** Set aside the proof outline. From the introduction alone, what would lead a reader to ask this question about these objects? Separately, what did prior work establish, what remained open and what does the new result change? Compare that account with the relevant literature you found. Restore missing context if a reader could name the nearest predecessor yet miss a distinct route or special case that changes how the contribution should be understood. Then check how the proof idea addresses the difficulty. Point to the sentences supplying the answers. Do not fill missing links from your knowledge of the body. Then cross-check those answers against the source anchors, including constants, quantifiers and the attribution of methods. This same-context exercise detects omissions and mismatches; it is not a test with an unfamiliar reader.

**Repair the diagnosed problem and repeat the affected check.** If the result is buried, move it; if a connection is missing, write that connection; if background obscures the question, shorten or relocate it. When the body changes, revisit the affected introduction claims. Deliver the prose, with a brief review note stating any unresolved substantive issue. Do not substitute a compliance checklist for the introduction or claim that following this process guarantees good writing.

Explain the main hypothesis in a form the intended reader can use. If the standard definition hides the quantity compared in the proof, give a verified equivalent test with its conventions and scope. A short calculation on an example already in the introduction can show what the test measures. Keep any definition needed for later arguments at its point of use.

For a long paper, close the introduction with a guide to the actual sections. Say where each major argument is developed, what it supplies and where that result is used. Group sections that serve one purpose. Include enough of the proof idea to explain the order, and check section references after restructuring. A short note with a transparent route may need no separate guide. Respect the author's format and avoid fixed paragraph counts.

A specific failure of a natural extension can illuminate the theorem; a list of assumptions the paper does not need usually adds nothing unless a verified comparison makes it informative. Avoid invented history and applications. For repetitive or apologetic framing, use the [anti-defensive diagnosis](anti-defensive-interface.md).

## Transfer arguments and informal overviews

### Explain a transfer at the point where the old argument changes

When extending an established result to a new setting, identify the relevant earlier theorem, the property its proof uses that is unavailable here, and the replacement actually established in this paper. State what survives unchanged and where assumptions or constants change. Do not invent a failed step if the contribution is a new application rather than a new proof mechanism.

For a cross-field method, give the necessary correspondence between objects and explain how the imported conclusion returns to the original problem. A useful explanation names the estimate, compactness principle or construction that does the work; merely naming another field does not. Preserve the target manuscript's notation and introduce new language only when it earns its place.

### Make the simplifications in a proof overview explicit

If a sketch suppresses error terms, replaces an object by a model, or temporarily ignores a boundary case, say which simplification is being made and point to the formal statement that restores it. If no such statement is available, preserve the gap. A heuristic should explain the mechanism without being mistaken for the proof. A result for a modified equation or larger class must remain distinct from a result for the original problem.

These are optional exposition tools supported by the [corpus models](author-models.md), not requirements to lengthen every introduction or accepted abstract.

## Examples and abstraction

Use an example before an abstract definition when the reader otherwise lacks a mental model for the definition. Use counterexamples to explain why an assumption, formulation, or hoped-for strengthening is necessary.

Do not make "examples first" automatic. A short standard definition may be clearer first for specialists. Whichever order is chosen, signal it and connect the example to the exact feature it is meant to illuminate.

Examples should do mathematical work: motivate a definition, test a boundary, expose a failed implication, or preview a mechanism. Remove decorative examples with no downstream role.

## Theorems, lemmas, and proofs

State a theorem before proving it, with enough local context to understand its hypotheses and conclusion. A formal statement should not depend on an ambiguous pronoun or an object chosen only inside a previous proof.

Follow the manuscript's numbering scheme. By default, omit optional descriptive titles on theorems, propositions, lemmas, corollaries, definitions and remarks. Introduce a result in the preceding prose when its role needs explaining. Keep established names, attributions, author conventions and useful titles that readers rely on for navigation. Preserve labels and cross-references.

Check where the hypotheses change before grouping results. Keep a direct consequence with the general result when both hold under the same assumptions. If the next conclusions share an extra hypothesis, state it at the start of their group so a reader can find exactly where it takes effect. A paragraph break may suffice.

Use lemmas to factor a proof when they create clear interfaces or isolate distinct ideas. Avoid both extremes: a monolithic proof with hidden structure and a parade of trivial lemmas that obscures the main argument.

Explain the step on which the proof turns, where the reader needs it. Describe an obstacle only if it is central and helps the reader understand that step. A direct argument can start with the mathematics. After a key lemma, show how it advances the theorem if the next application leaves that unclear.

For a known input, [check the source and hypotheses](mathematical-integrity.md#citations-and-originality) and cite the result at the point of use. Give the relevant formula or conclusion and any necessary change of normalization. Prove what the citation leaves open. Include a proof of the known result itself when the author requests a self-contained treatment or its argument is central to the contribution.

A proof overview should reveal a decisive relationship, not only name techniques or list sections. For an estimate this may be the term that absorbs an error; for a gluing argument it may be the compatibility supplied on overlaps. Use the mechanism actually in the source. Allocate detail by the reader's difficulty: expand the unfamiliar choice or implication, and keep routine steps concise without hiding dependencies. A research paper and a beginner's learning edition need different amounts of expansion.

Write calculations in the direction a reader can follow. In a long computation, clarify a substitution or change of goal that would otherwise be hard to reconstruct. Omit commentary that merely repeats a display. Never use a proof-ending symbol to conceal a missing argument.

### Keep the proof thread continuous

Local correctness does not by itself make a proof readable. In a proof with several stages, name the target quantity, contradiction, or persistent family near the beginning and keep that object visible through the argument. Give stable notation to an object that is constructed in one stage, selected in another, and used at closure.

Keep the main implication or equation chain together whenever possible. A long approximation, regularity, sign, or boundary justification may follow the main chain if the paper clearly says which formula is being justified; after the detour, explicitly return to that formula. If an auxiliary lemma is proved first, state its exact substitution into the main proof rather than expecting the reader to infer the connection.

At the end of a multi-stage proof, identify the earlier outputs being combined and verify that their quantifiers concern the same object. Typical failures are combining “every candidate” with an unstated candidate, selecting a subsequence twice, changing a parameter after an object depends on it, or proving estimates on two different domains.

Use a compression test during revision: read only the proof's opening, phase transitions, displayed connecting formulas, and closing paragraph. Those pieces should still reveal the target and the complete causal route. If the main object from the theorem statement disappears, repair the proof spine before polishing individual paragraphs.

### Factor technical arguments at genuine interfaces

Turn a technical passage into a lemma when it has a precise input-output statement, will be invoked later, or would substantially interrupt the proof that uses it. State and prove that lemma before the main invocation. If its proof is self-contained but secondary to the paper's conceptual mechanism, place the proof in an appendix and give an explicit forward pointer with the lemma statement. The reader should never have to guess whether a formula being used is assumed, previously proved, or scheduled for proof much later.

Keep a short calculation or one-use substitution inside the proof. More lemmas do not automatically mean more clarity: avoid a sequence of ceremonial results whose statements are harder to follow than the continuous argument. During final review, ask whether each extracted lemma creates a reusable or conceptually meaningful interface, and whether every long detour left in the main proof is genuinely part of its central mechanism.

## Notation and mathematical sentences

Design notation before it proliferates. Prefer a small, consistent alphabet over nested subscripts and ad hoc renaming. Do not use the same symbol for different objects in one live context.

- Define variables at first appearance.
- Do not begin a sentence with a bare symbol when a noun can identify the object.
- Connect neighboring formulas with words that state their logical relation.
- Use prose for logical verbs instead of forcing punctuation or symbols to carry them.
- Punctuate displayed mathematics as part of the sentence.
- Remove symbols that add no information.
- Preserve deliberate repetition when synonym changes would blur a technical distinction.

Read prose once while mentally replacing substantial formulas with placeholders. The sentences should still reveal the argument's direction.

## Natural mathematical prose

Prefer accurate, direct sentences. Vary sentence length and structure enough to avoid mechanical rhythm, but keep parallel structure for parallel mathematics. Repeat the mathematical noun when a pronoun could refer to several objects.

When a paragraph feels disconnected, inspect the mathematical subject and purpose of each sentence. Connect established information to the next new point, and separate genuinely different jobs when needed. A transition word cannot replace a missing implication. Retain a natural sentence rhythm rather than compressing several readable steps into one dense sentence.

Avoid:

- vague authority such as "it is well known" without an appropriate source or proof;
- promotional adjectives and unsupported statements of importance;
- formulaic opening and closing paragraphs;
- strings of participial phrases that imply consequences not established;
- excessive signposting that announces rather than explains;
- synonym cycling for fixed mathematical terms.

The author's voice may be present in motivation and informal remarks, but formal claims must remain distinguishable from opinion or heuristic explanation.

## Select information and integrate revisions

Correct and relevant information still needs a purpose at its present location. For background, literature details and explanatory sentences, ask what the intended reader would lose here if the item were deleted or moved to its point of use. Keep an explanation that resolves a real ambiguity even if it follows from a definition. Defer an otherwise useful detail when the reader does not yet need it; omit it within an authorized structural edit when it serves no current or downstream purpose. Necessary scope, evidence and an unfavorable result affecting the conclusion cannot be removed for economy.

Read related paragraphs together and identify the understanding each adds. Different wording can repeat the same introduction of a method, contribution or background. Merge, shorten or redistribute such material while retaining the causal connections and credit. Conversely, an abstract's summary, an introduction's explanation and a theorem's precise statement can repeat a result for different purposes. A learning edition may also need a worked example and a return to the general statement.

When several rounds have appended explanations, revise the affected passage as a whole. A request to clarify a point may call for replacing a sentence or reordering the argument rather than adding another sentence. Preserve accepted mathematics, explicitly protected wording and author decisions; earlier unprotected wording is not automatically permanent. Recheck the passage with its neighbors for a clear focus, first-use comprehension and links between claims. Use the smallest coherent unit that resolves the problem, not a fixed paragraph quota.

## Revision passes

For a substantial paper, separate at least these concerns:

1. **Mathematics:** reconstruct definitions, claims, and proofs.
2. **Reader:** follow first appearances, motivation, and dependency order.
3. **Sources:** check theorem interfaces, history, and originality claims.
4. **Language:** improve cadence, precision, and paragraph function without semantic drift.
5. **Production:** check versions, references, figures, and builds.

Do not report that a paper is finished when only the language or typesetting pass has succeeded.
