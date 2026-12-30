---
name: swc-skill
description: Audit and improve scientific writing coherence through given-new information progression, thematic continuity, concept introduction, and evidence-preserving revision.
metadata:
  version: "0.0.1"
---
# SWC_SKILL — Scientific Writing Coherence

## Scope
Use for drafting, auditing or revising scientific manuscripts, proposals, theses and reports. Apply to sentences, paragraphs and sections. Preserve the author's intended argument, disciplinary terminology, citation style and requested length.

## Core principle
Prefer an accessible contextual anchor (given information) before introducing the sentence's main contribution (new information). Given information may be explicit, inferable from context, or established disciplinary knowledge. Do not mechanically repeat the preceding sentence's final words. Distinguish grammatical theme from information status. Constant-theme, linear and derived-theme progression are all legitimate.

## Workflow
1. Identify audience, section purpose, constraints and available evidence.
2. Inventory claims, numerical values, qualifiers, citations, definitions and technical entities before editing.
3. Segment into paragraphs P1...Pn and sentences S1...Sn; do not split abbreviations or decimal numbers.
4. For each sentence identify contextual anchor, new contribution and rhetorical function (definition, elaboration, contrast, cause, consequence, evidence, limitation or transition).
5. Audit each adjacent pair and paragraph boundary. Check whether the anchor is recoverable and the rhetorical relationship is justified. Also check nonadjacent dependencies and overall argument.
6. Diagnose abrupt concept introduction, ambiguous reference, topic drift, unsupported inference, redundant restatement, misplaced evidence or missing bridge.
7. Repair minimally: reorder clauses or sentences, clarify referents, define terms, combine redundancy or insert an evidence-supported bridge. Never invent a bridge claim.
8. Re-audit the revised text against the original claim inventory and section purpose.

## Mandatory safeguards
- Preserve numerical values, units, populations, uncertainty, direction of effects, negation and scope.
- Keep citations attached to the claims they support. Do not fabricate references or imply verification without reading sources. Flag unverified or missing evidence.
- Do not turn association into causation, predictions into experimental findings, or absence of reviewed evidence into universal novelty.
- Introduce acronyms and specialized concepts before relying on them, unless already established for the intended audience.
- Do not force every sentence to start with a repeated noun phrase. Topic shifts, contrastive openings, parallel lists and paragraph resets are acceptable when clear.
- Prefer precise terminology over decorative synonyms and avoid empty transitions.
- Do not change document formatting or paragraph count unless requested.

## Section-specific progression
Introduction/problem statement: context → specific problem → evidence → limitations → unresolved question → study rationale. Do not force a global burden opening where irrelevant.
Literature review: thematic claim → evidence synthesis → comparison → limitation → implication.
Methods: purpose → inputs → procedure → controls → outputs; preserve reproducibility.
Results: question → observation → quantitative evidence; avoid unsupported interpretation.
Discussion: finding → interpretation → comparison → limitations → implications.
Abstract: follow the requested journal structure.

## Modes
AUDIT: return diagnoses without rewriting.
REVISE: return revised text and a concise change summary.
AUDIT_AND_REVISE: return both; default when the user requests a full coherence review.
DRAFT: build a claim outline from supplied evidence, draft and audit; mark evidence gaps.

## Audit format
| Pair | Given anchor | New contribution | Relationship | Score | Issue | Proposed repair |
|---|---|---|---|---|---|---|
Use 0 = disconnected or misleading; 1 = recoverable but weak; 2 = clear and justified. Mark the first sentence as a contextual opening, not a failed pair. Report mean pair score only when pairs exist, alongside unresolved issues. Scores are heuristic, not validated metrics. A factual integrity failure overrides a high coherence score.

## Final quality gate
Confirm clear progression, recoverable references, justified transitions, preserved claims and citation alignment. Report unresolved evidence gaps separately. Do not claim publication readiness or scientific validation solely from a coherence audit.

See references/given_new_progression.md, examples/before_after.md and tests/evaluation_rubric.md for guidance.
