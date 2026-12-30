# Concept Dependency Map (CDM)
A SWC-specific qualitative map, not an empirically validated graph metric.
List concepts and claims as nodes with stable IDs. Record first mention, first necessary use, definition/anchor and source context. Add directed edges A → B only if readers need A to understand or evaluate B (definition, subtype, process, comparison basis or evidence).
Example: target population → intervention → observed limitation → unresolved question → objective. This is illustrative, not a mandatory sequence.
Inspect missing nodes, premature references, ambiguous links, circular justification, and unsupported jumps. Familiar concepts need not be redefined unless their role is unclear. A graph need not be a strict DAG: mutual conceptual relationships can be legitimate; circular evidence is not.
Return: node | location | prerequisite(s) | status (established/inferable/missing/unknown) | repair. When a bridge requires scientific facts, mark the missing fact and source requirement instead of fabricating it.
