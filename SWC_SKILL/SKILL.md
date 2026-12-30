---
name: swc-skill
description: Draft, audit and revise scientific writing for given-new information progression, thematic continuity, paragraph unity, conceptual dependencies, rhetorical logic and evidence preservation. Use for scientific manuscripts, research proposals, problem statements, theses, literature reviews, methods, results and discussions, especially sentence-by-sentence coherence review.
---
# SWC_SKILL — Scientific Writing Coherence

Version 0.0.2 (development).

## Choose mode
- AUDIT: diagnose; do not rewrite.
- REVISE: deliver clean text and brief material-change/evidence notes.
- AUDIT_AND_REVISE: diagnose, revise and recheck; default for full review.
- DRAFT: outline from supplied evidence, draft, audit; mark missing evidence.
Follow user constraints (length, paragraph count, language, citation style, formatting). For one-sentence review, use its available surrounding context; flag context not supplied.

## Core workflow
1. Establish audience, section purpose, units of text, and source availability. Index paragraphs P1... and sentences P1.S1... without splitting abbreviations, decimals or citations.
2. Inventory claims before editing: entity, relation, polarity, quantities/units, population/conditions, uncertainty, evidence status, citation IDs. Separate observed results, reported findings, predictions and proposed work.
3. Map each sentence: recoverable given anchor, new contribution, grammatical theme as needed, intended rhetorical relation to context. Do not assume theme equals given.
4. Audit connected pairs and nonadjacent dependencies; inspect paragraph purpose, topic continuity, concept prerequisites and section trajectory. Use [sentence audit](protocols/sentence_audit.md), [paragraph audit](protocols/paragraph_audit.md) and [concept dependency map](protocols/concept_dependency.md).
5. Diagnose specific defects, not merely missing transition words. Accept linear, constant, derived and split-rheme progression, or a purposeful topic reset, if the link is recoverable. Read [theory](references/given_new_progression.md), [patterns](references/thematic_progression.md) and [rhetorical relations](references/rhetorical_relations.md) when ambiguous.
6. Repair with the least disruptive justified change: clarify antecedent, change clause focus, move existing definition/evidence, combine repetition, reorder dependencies, or add a non-factual signpost. Add substantive bridge claims only when supplied or independently verified and permitted. If the argument needs missing evidence, flag it rather than inventing it.
7. Apply [evidence integrity](protocols/evidence_integrity.md) before and after editing. Compare inventory and citations with source text. Separate unverified source claims from unsupported inferential leaps.
8. Re-audit changed pairs, paragraph boundaries and downstream dependencies. Use [scoring](protocols/scoring.md) and the [anchored rubric](tests/evaluation_rubric.md) for requested detailed assessments. Report critical errors, unresolved gaps and scope limitations; never imply scientific validation from a coherence score.

## Output
AUDIT table: location | given anchor | new contribution | rhetorical relation | issue/severity | proposed repair. Mark opening/reset appropriately. For long text prioritize material issues unless exhaustive review requested. Provide a concept dependency table and paragraph map when relevant.
REVISE: clean text first unless user requests audit first; list material changes and unresolved evidence separately. If no change improves the text, say so. When modifying a document preserve its formatting and original citations unless authorized otherwise.
DRAFT: outline claim-evidence chain before generating text; do not fill gaps with imagined findings.
For section-specific progression use [section guide](references/section_progression.md). See [worked examples](examples/before_after.md).

## Non-negotiable quality gate
- Preserve technical meaning, numerical values, denominator/time frame, comparators, methods, definitions, uncertainty, negation and scope. Avoid decorative synonyms for precise terms.
- Keep citations with the actual propositions supported; never fabricate citations, novelty or verification.
- Do not convert association to causation, prediction to experimental confirmation, or a limited search to proof of universal absence. Do not quietly delete difficult claims; flag them or explain any authorized qualification/removal.
- Use explicit anchors where needed; do not mechanically repeat the previous sentence ending or force every sentence into the same syntax.
- Preserve legitimate contrast, disciplinary conventions, paragraph openings and coherent text.
- A critical integrity failure overrides any coherence score. No claim of publication readiness or empirical efficacy is warranted by this skill alone.
