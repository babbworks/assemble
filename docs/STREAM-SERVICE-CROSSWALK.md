# Stream and Assemble: capability-by-capability crosswalk

Status: design exploration. This is a mapping of questions and obligations, not a list of completed bridges or a conformance claim. Baseline is the [adopted amended gen-spec-2](https://github.com/babbworks/stream/blob/c0ea5e28c2e1a70f2a4f5a25f0c54ae3daf5854e/spec/versions/gen-spec-2.md) and [freeze record](https://github.com/babbworks/stream/blob/ddc065509a083446414c2e104a5d0e4613fac172/design/gen-spec-2-reference-pack/FREEZE.md). Old implementations are inputs to evaluation, not constraints on the result.

## Reading the table

A business operation may require zero, one or several Stream acts and may require external work. Each row names candidate semantic relationships to investigate, not a choice of coordinate. Actual compilation depends on the purpose census, legal coordinate and role derivation, phase, profile, explicit authority and complete bridge. No absent bridge becomes valid through this table. Read restrictions and external effects remain separately governed.

| Service/capability | Business responsibility | Stream questions to settle | Outside log / derived reading |
|---|---|---|---|
| ABC capture | Keep an attributed original intention or source. | Is the proposed act a report, sample or enacted statement; what are subject, object, owner and typed value? | Original bytes, access policy, availability and version. |
| ABC commitments | Express proposed parties, terms and scoped decisions. | Which exact relation, consent, authority and citations express each distinct act? | Drafts, external party authentication and evidence of acceptance. |
| Questions capture | Preserve a question and source without invoking work. | Which declared kind and complete bridge capture this meaning without falsely asserting an answer? | Original bytes, dedupe assistance and question list Lens. |
| Questions review | Record an attributable review of an exact question. | What judgment type, actor/grant, target citation, phase and scope apply? | Rendering, review explanation and evaluator implementation. |
| Preparation | Select exact material and frame a bounded bundle. | What represents selection, inclusion, composition digest and review as separate acts? | Versioned manifest and retained artifacts; compute staleness through a Lens. |
| Planning | Set time, dependencies, estimates and resource intentions. | Which anchors, horizon fields, typed values or permitted books actually apply? | Calendar presentation and estimates; no implicit conserved quantity. |
| Dispatch | Issue a scoped request to a specific recipient with exact inputs. | Which request, consent and grant acts are needed; what cites the frozen package? | Transport, request/attempt identity, provider state and acknowledgements. |
| Execution | Carry out accepted work. | Which attributed observations and effect evidence belong in records, and under whose scope? | The worker, external permissions and side effects. |
| Operations | Capture attempts, progress, use and observations. | Which observations merit samples, instants or paired intervals; what time anchors apply? | Hooks, buffering, source clock details, dropped-event and privacy policy. |
| Returns | Receive and verify outputs. | What record identifies source, target request, artifact digest and verification judgment? | Durable artifact access and provider receipt; receipt is not approval. |
| Digests and coverage | Summarize inputs and selection. | Does a retained digest artifact need an act and citation; how is evaluator identity recorded? | Reproducible Lens, computation method, omissions and completeness limits. |
| Review | Evaluate a specific claim, question, bundle or artifact. | How are reviewer identity, authority, exact subject and typed judgment represented? | Human or agent reasoning, source materials and UI. |
| Join | Form and review changes against a target baseline. | How are proposal, review and authorized target action separately bridged and cited? | Actual target transaction, baseline comparison and native authority. |
| Staging/promotion | Apply a reviewed action to a target. | Which authorization act precedes or follows the external effect; how is outcome reported? | Target transaction, durable receipt, reconciliation and compensation if available. |
| Publishing | Select, build, approve and release material. | Which distinct editorial decisions, artifact citations and release acts are necessary? | Builders, channels and provider delivery; output can exist without approval. |
| Filing | Preserve identities and access to artifacts. | Which durable references, retention decisions and citations are needed? | Actual storage, verification and availability controls. |
| Logger | Capture and read purposeful activity. | Which forms have declared bridges, and which are merely reports or observations? | Authenticated ingress, source payload and labelled Reader view. |
| Reader / Lenses | Replay and derive scoped views. | Which profile, fold position, stratum, anchor and supporting citations are included? | Indexes and caches; a Lens is disposable and does not alter legality. |
| Writer | Submit acts with per-board serialization. | How are canonical identity, first refusal, retry and board ownership surfaced? | Durable queue, process coordination and recovery require implementation. |
| Genero | Route and integrate calls and effects. | How is a fully composed act submitted and its actual result surfaced? | Scheduling, provider adapters and receipt reconciliation. |
| Bonjour | Discover and invoke organizational work. | Which invoked operation asks Writer to record what, and under whose grant? | Configured Git, gh, identity and providers; CLI routing does not create authority. |

## Concrete coordinate caution

Appendix B places NOTE at c74: an initiable reported-frame, other-effect, is-relation position requiring subject, object and a typed value. Whether a particular reported note belongs there depends on the actual role sources and F/S/O derivation; c74 is not a universal Logger or Questions coordinate. A sample or instant can describe a reported ending where an end phase has no matching begin, but an actual operation still needs the appropriate declared form and validated bridge.

QUESTION is c83, secondary to ESTIMATE c82. Under §2.8 it is a generic secondary act against a live matching antecedent, subject to same board, stratum, frame and roles, and the applicable phase rules. At c83 F=1, so it is reported and record-only; it does not apply an enacted effect. It is not a general-purpose “capture a question” verb. Likewise a name such as COMPLETE or CANCEL does not establish a broad software workflow operation. A form must express the relation's specified effect; it cannot gain semantics from its name.

## Worked design cases — deliberately unresolved

### A. Capture an original question

Input includes exact content, source, caller and selected scope. Decide if canonical text preserves the required original; otherwise retain the exact bytes externally and cite their digest. Determine an appropriate question kind, subject/object and role sources, whether this is a report or another permitted stratum, the actual coordinate, phase, required citations and authority/admission behavior. Produce a full bridge with declared loss, followed by discriminating vectors. Only then can Questions submit through Writer. A list or status is derived over a defined fold and does not itself create a new task or assignment.

What is not yet known: the actual bridge, how a universal question identity relates to the accepted act and artifact, and whether an existing profile admits the desired scope. The operation is therefore a design candidate, not a working Stream recipe.

### B. Observe service progress

A service emits an identified observation with producer, observed subject, data, source sequence, collection scope and its source clock. A Genero adapter authenticates the producer and maps the declared form. If a valid sample bridge is chosen, the sample posts nothing and consumes no grant use, but the service must still enforce ingress access. An observed completion without a known compatible begin cannot be represented as an end phase merely because it is reported; consider a permitted sample or instant form. A Lens calculates duration or rates only where the actual inputs, anchors and gaps justify it. External device control remains outside Stream and outside the current design scope.

### C. Promote a reviewed change

Join identifies a target baseline, a proposed change and the exact review it depends upon. Its operation specifies the ordering of any Stream authorization, native target effect and recorded receipt. If Writer accepts an act but the target rejects a stale baseline, the result says so. If the target commits but the response is lost, the outcome remains unknown until the target owner can resolve the stable request key. A later receipt or correction cannot rewrite the earlier accepted act. No design here promises atomicity across the two systems.

## Bridge and vector worksheet

For every operation: state user meaning; source and claimant versus recorder; spec revision and profile hash; purpose-kind census identity and full bridge reference; exact c and verb; role derivation and typed values; phase and interval key; stratum and prior citations; board and effect placement; required grants and any consent; expected books effect; annotations and declared loss; refusal conditions and earliest clause/code; effect owner and receipt; and test vectors including missing values, invalid citations, stale authority, retries and mismatched roles. Mark every unfilled cell as a blocker or explicit unknown. A preview can test a candidate, but only the actual admission determines legality.
