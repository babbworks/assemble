> **Imported reference — committed-snapshot.** Captured 2026-12-01; sanitized and links adjusted. Statements and test results describe their source date, not a fresh audit. See [import policy](../../../../docs/IMPORT-POLICY.md).

# Agent reference: refine a MAKE question

Use this procedure only when the task asks you to review or improve a native
MAKE question. The native question and its review record remain authoritative;
your wording is a proposal.

1. Read the question by its native ID and note its current revision and review
   state. Do not work from a copied question list when a current native record
   is available.
2. Read the latest ten adjustment-context events with
   `assembly --root "$MAKE_DATA_ROOT" question-context state Q-ID --limit 10`.
   Page older entries only when a specific earlier instruction is needed.
   The response reports the complete count and chain head, so do not fetch the
   whole history by default.
3. Preserve explicit owner guidance and constraints. Treat agent rationale as
   a proposal, not owner direction. Routing metadata can help scope a question;
   it does not establish bank ownership or reuse rights.
4. Create a new linked candidate through the Preparation Bundle operation.
   Keep the source question, its revision, review and status unchanged. Include
   the exact source ID and reviewed revision in the candidate lineage.
5. Append one short context event against the source revision: use
   `rewrite-request` for the requested adjustment or `agent-rationale` for a
   compact reason. Stay within the 500-character limit. Do not copy the full
   candidate wording, prompt/response transcript, hidden reasoning or source
   material into the context journal.
6. Preview each write and apply only the exact preview hash. A stale revision
   or changed event-chain head means reload and prepare a new preview. Do not
   accept, reject, retire or supersede the candidate; leave that to native
   review.

If the task supplies owner guidance, preserve its exact wording and source
reference in the candidate's supported preparation context. The universal
guidance-tuning schema (global versus bank-specific rules, examples and
constraints) is still an owner decision recorded as Q-AB-03. Do not invent a
bank policy to fill that gap.

The complete command and record contract is in
[`../question-adjustment-context.md`](../question-adjustment-context.md).
