# SWC_SKILL
**Scientific Writing Coherence — v0.0.2 (development)**

A model-agnostic instruction package for scientific writing, not a grammar checker or evidence-generation system. Its central distinction is between information progression, conceptual dependencies, rhetorical validity and factual integrity.

## Use
Load SKILL.md with its linked resources in a compatible skill mechanism or supply those files as context to an LLM. Native installation across platforms has not been tested.

Example: “Apply SWC_SKILL in AUDIT_AND_REVISE mode to my problem statement. Review each sentence and paragraph boundary, preserve all citations and numerical claims, and flag missing evidence. Keep one paragraph.”

Modes: AUDIT, REVISE, AUDIT_AND_REVISE, DRAFT. Users can request concise or exhaustive audits.

## Package
- SKILL.md: core workflow
- references/: linguistic foundations, progression patterns, rhetorical relations, section guidance
- protocols/: sentence and paragraph audit, concept dependency map, evidence integrity, scoring
- examples/: synthetic examples
- tests/: development cases, rubric, evaluation design and structural validator

## Validation status
The 100 synthetic development cases include clear and defective passages, including matched contrast cases. They are not independent held-out data, a validated measurement instrument or evidence of performance gains. See tests/evaluation_protocol.md for a proposed blinded evaluation.

Bibliographic records are linked in the theory reference. The scoring and dependency procedures are project-specific operational heuristics, not measures attributed to the cited authors.

No license has been selected; public visibility does not itself grant reuse rights. Human scientific review remains necessary.
