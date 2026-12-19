# Assemble re-pin to Stream freeze f43a4b4

This is a synthetic, local lab re-pin. It is not a Stream conformance, consent, authentication, production-readiness or speed claim. The Assemble base is `a61e8239e85f1e3101e6a77fc676e340873d0d04`; the branch is `codex/assemble-repin-f43a4b4`. Stream was inspected through an independent temporary checkout and was not edited or vendored.

Implementation commit: `0ecac6bebf87f5fa975a9cd7392b0de311cdad3d`. The branch tip also includes this handoff and the tracking updates.

## Pins and verification

| Material | Exact identity |
|---|---|
| Stream freeze commit | `f43a4b4ca72077f70c79d09838e2fc431224122d` |
| Spec, both pack and version file | SHA-256 `e1e5531a5dbb10b68623958faaa9998921537c0b9a1b2bb5879ccf2123758ef7` |
| Reference kernel | SHA-256 `564ef3b62960504c42f26d6c417257190756f23a00f2df870ce8e6a7acf8e3cb` |
| Category kernel / category module | `797ccbae89ed95d0e4d3f8473578c4f8a0e694545ab2b7489c40a159c15d7642` / `0fb93024d1b31165f6ac08fd4b8d37346831d6b96fb0f706ee7675e5e062a023` |
| Independent second kernel | SHA-256 `d0f294b59e3122e6a791d9c4d18eba26bb248b329ae7a879ac3aa44c74ed089b` |
| Pack manifest | SHA-256 `0118340dc110423e191c180ac2da812f2b9535ae3567cf90188a75e35160913f`; all **58 listed entries** verified. One historical candidate spec is present but not listed in that manifest. |
| Prior kernel / history pin | Stream `ddc065509a083446414c2e104a5d0e4613fac172`; kernel SHA-256 `18900846eb96242358f68cd9145b647b7a445a7bc878bbda5b9e03e02cce1f6c`; arrival-order `reference-empty-chain-v2`. |
| New history pin | `reference-canonical-order-dag-v1`, as computed by the new reference. Local frame format remains an Assemble lab format, not a Stream wire assertion. |

The loader accepts only either exact kernel hash and uses separate Python module identities. It verifies kernel bytes on load; the recorded spec and manifest hashes are pinned constants and are checked separately by `verify_freeze_pack`, not automatically reverified on every Writer opening. A new board opening records the selected kernel, history construction and, for the new pin, the spec and manifest hashes. An old log is reopened with its old kernel and is refused with the new pin; it is not rewritten or silently interpreted under the new history rule. A test creates a synthetic log with the actual base checkout, opens it from this branch under the old pin, and verifies both journals remain byte-identical. Another checks that two independent captures in opposite order have equal new canonical-history digests and distinct old arrival-order digests; this is a bounded example, not a general equivalence proof.

This lab replays histories and does not make a speed claim; the new reference recomputes canonical order. The pack's unmodified conformance run executed **214 tests with one error** because one test refers to a machine-specific absolute fixture location. The pack and original lab layouts each pass **214/214** when that one read is redirected to the manifest-verified `reference/pairs-crosswalk.csv`. [The runner](../tools/replay_stream_freeze_tests.py) verifies the pack and layout copies, reports the substitution, and does not edit Stream. The freeze's own `FREEZE.md` and README contain historical staging language; the observed checkout commit is the source for the landing statement.

## DIGEST-01 and material

The new reference accepts the full `sha256:<lowercase hex>` typed `m`; the bridge does not strip the tag. Synthetic long, binary, private and third-party originals are stored externally and their exact bytes and source are recovered through a reported `accepted_record_only` capture. Inline public/self text continues to work. Missing, corrupt and present-verified material remain separate outcomes. Tests cover rejection with the actual Writer verdict, material orphaning, failed material write before act submission, uncertain append, lost response after append and retry without a duplicate record. The tests simulate failures, not hardware power loss or multi-host durability.

A `third-party` rights label is provenance, **not consent**. The test confirms that a mismatched local caller label is rejected and that a matching label can read the material; that label is not authenticated and there is no production access control or consent-verification mechanism. A digest, a profile pin or a registry entry grants no access. Do not use real sensitive data in this lab.

## Kind and facet qualification

The plain reference still returns **712** for each tested `define_kind` request even under the synthetic owner's explicit grant. The separately verified `CategoryKernel` accepts and logs uncategorized definitions for the proposed capture, topic, service and sensitivity names, refuses an ungranted stranger with `702`, and replays the synthetic history with matching history and effect digests. Synthetic generic reported captures and three separately cited assertions were accepted in that isolated probe.

Those positive results are **not a qualified Assemble facet bridge**. In both plain and category probes, a reported assertion with an undeclared kind was also accepted; in the category probe a proposed child-shaped name was accepted without any parent declaration. The interface tested has no explicit parent field, so the dot in that name is not treated as proof of an actual parent relation. An unresolved citation refused with `603`. The probes therefore do not establish a validated kind tree, parent/unit refinement, a complete purpose bridge, correct effect-owner derivation or all required refusal vectors. `ASM-F-001` remains open. The production-facing lab still emits separate **unmapped plans**, not facet acts; no fabricated digest, grant or act receipt is reported. Frame-versus-individual-act equivalence remains unproved for facets.

## Candidate kind tree and bridge census

The following names and units are proposals for testing, not registered Stream vocabulary. Dotted names are labels here, not proof of a parent relation. The lab's `topic`, `service` and `sensitivity` labels are aliases, not proof of kind admission. A sector profile would declare its exact hash, tree, canonical units, types, permitted vocabulary/cardinality/assertors and scope before any board opens; no default or profile name alone supplies authority.

| Candidate | Proposed kind / value | Coordinate and owner | Grant, citation and current status |
|---|---|---|---|
| Question capture | `assemble.capture.question` under `assemble.capture`, unit `record`; one singular `k`; `m` text or tagged external digest. | Candidate reported instant c66/c74 only after deriving F/S/M/O and the named object's owner; the current working capture omits `k`. | Record-only generic lab path needs no grant use; ingress still needs a real access policy. Registered kind and purpose bridge remain unmapped. |
| Activity capture | `assemble.capture.activity` under the same proposed root/unit, one `k`; `m` text or tagged digest. | Same candidate coordinate and derivation obligations; no inference that logger, claimant or recorder owns the subject. | Same; kind and purpose bridge unmapped. |
| Topic facet | Candidate `assemble.facet.topic` under `assemble.facet`, unit proposed `classification`; one `k`, one typed value from the declared topic vocabulary. | Proposed separate reported instant assertion; coordinate and effect owner unresolved until the capture record's named owner is resolved and the bridge is specified. | Must cite the capture act digest. Candidate only, not submitted. |
| Service facet | Candidate `assemble.facet.service`; same proposed root/unit; one declared service value. | Same unresolved coordinate/owner and separate-act requirements. | Candidate only, not submitted. |
| Sensitivity facet | Candidate `assemble.facet.sensitivity`; same proposed root/unit; one value, at most one in the declared scope. | Separate recorded claim; sensitivity is also envelope policy and is not a kernel authority promotion. | Candidate only, not submitted; a label is neither consent nor authorization. |

Each eventual enacted definition or effect must cite its own covering grant at effect time; the owner has no bypass. Record-only generic acts exit without grant use under this reference, which does not authenticate the caller or authorize reading. The source claimant, recorder, operator stance, Stream principal, target owner and any authenticated principal remain distinct. Exact parent/unit refinement, sector-profile placement, cross-owner O derivation, grant scope, retention and effect owner are unresolved; a definition name or successful generic act does not settle them.

Each eventual facet needs its own stable request key and actual per-act receipt. The capture key identifies the capture only; a frame position or frame digest is not a facet act identity. Reordering, retagging or retry must preserve capture identity and must not double-produce an assertion. The key derivation and conflict policy for facet acts remain to be authored and tested; the lab does not invent one. Partial results must report the capture and each separately judged facet, including refusal or unknown, with no implicit atomicity.

**Declared candidate loss:** a facet records an attributed claim, not the truth of the classification or consent of the subject. Missing or undisplayed facets do not mean a negative assertion; independently asserted values do not silently merge or confer authority. Text or digest citation does not carry its original bytes, access rights or evidence by itself. The transport frame has no Stream act identity and does not make its contents atomic.

**Required discriminating vectors before qualification:**

1. Define each root and child by the actual authorized opening/`is` path; undeclared kind and absent/widening parent must refuse, while a properly narrowed child succeeds. Test both plain and category modes, including replay and category configuration. Current undeclared-kind acceptance and lack of a discriminated parent relation leave this gate open.
2. Verify each c/phase/stratum/s/o/k/m and owner derivation against the census, including same-owner and cross-owner cases, unknown owner refusal, absent roles, typed `m`, unauthorized actor and exact first failure clause. No English-name mapping alone qualifies a coordinate.
3. Cite the exact accepted capture; missing/unresolved or wrong-board/stratum citations must produce the applicable actual verdict. A citation, scope pin, asserted sensitivity or local caller label must never supply a grant.
4. Submit capture and each facet separately; compare individual versus frame expansion for exact act bytes, verdicts, clauses, split digests and receipts. Include independent interleavings, partial facet refusal, crash before/after each commit, retry, retagging and duplicate/conflict behavior.
5. Verify canonical-text exactness, tagged digest acceptance, wrong-algorithm and bare-digest refusal, exact external bytes and missing/corrupt states. Qualify consent and read policy independently of record-only admission.
6. Test declared vocabularies, cardinality and assertors including unauthorized tag injection. Confirm sensitivity and other facet assertions do not change Stream authority without an explicitly qualified profile promotion.

These vectors describe remaining work; current lab tests do not claim them all passed. Later operation kinds for relate, develop, review and spawn-return also remain unmapped.

## Reproduction

Set `STREAM_CHECKOUT` to the separate frozen checkout, `LEGACY_KERNEL` to the exact prior kernel and `LEGACY_ASSEMBLE` to the unchanged base checkout. The following commands exercise both pins and the cross-version replay test:

```bash
export ASSEMBLE_FREEZE_PACK="$STREAM_CHECKOUT/design/gen-spec-2-reference-pack"
export ASSEMBLE_FREEZE_REFERENCE_KERNEL="$ASSEMBLE_FREEZE_PACK/kernel/kernel.py"
export ASSEMBLE_LEGACY_REFERENCE_KERNEL="$LEGACY_KERNEL"
export ASSEMBLE_LEGACY_ASSEMBLE="$LEGACY_ASSEMBLE"
ASSEMBLE_REFERENCE_KERNEL="$ASSEMBLE_FREEZE_REFERENCE_KERNEL" python3 -m unittest discover -s tests
ASSEMBLE_REFERENCE_KERNEL="$ASSEMBLE_LEGACY_REFERENCE_KERNEL" python3 -m unittest discover -s tests
python3 tools/replay_stream_freeze_tests.py "$STREAM_CHECKOUT" --layout pack
python3 tools/replay_stream_freeze_tests.py "$STREAM_CHECKOUT" --layout lab
python3 tools/check_repository.py
```

With all of those inputs supplied, the full suite passed **94/94 tests under each pin**: the original 79 cases, adapted where the pin changes the expected result, plus 15 re-pin methods. Without the explicitly supplied external artifacts, tests that require them skip; a skipped run is not the full integration result. Preserve the frozen pack, legacy kernel and base checkout independently when reproducing. A further re-pin must verify all hashes and explicitly version any history or act conversion; do not reinterpret existing logs.
