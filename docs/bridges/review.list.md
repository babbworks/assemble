# review.list

**Purpose.** Show review verdicts and joins on a board as the log folds them.

**Stream compilation.** None (fold). Not an act, not authorization.

**Role sources.** Fold of GRADE c42 / DISPUTE c11 acts (bridges
`review-accept/1`, `review-refuse/1`) by the owner that cite a recognised
return, and ATTEST c10 acts (`review-join/2`) that the fold validates.

**Grant and ingress basis.** Reading grants and checks nothing.

**Allowed data and fields.** Request: `board`; optional `return_digest`,
`dispatch_digest`, `verdict`. Output: `reviews` (digest, position, return,
dispatch, verdict, reason, `latest` for that return) and `joins` (digest,
position, dispatch, returns, reviews, reason, `rival_joins`), `ignored`,
`fold`.

**Declared loss.** `latest` is the owner's latest verdict on that return;
earlier verdicts stay listed. No second status authority: dispatch status
comes from dispatch.list.

**Refusals.** Unknown field, malformed digest (710 at bridge-census), backend
unreachable → unknown, as the other lists.

**Evidence status.** Real-Writer test `test_review_list_folds_verdicts_and_joins`: verdicts with `latest`, filters, joins with returns, malformed digest 710, unknown field refused.
