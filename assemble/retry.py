"""Proposed refusal-key policy, not a Stream legality rule."""


def guidance(outcome, *, classification=None):
    """No implicit retry or unverified claim about a kernel refusal's cause."""
    if outcome == 'accepted_record_only':
        return {'same_key': 'recover_receipt', 'new_key': 'new_intent_only'}
    if outcome == 'unknown':
        return {'same_key': 'inspect_durable_journals_first', 'new_key': 'do_not_issue_until_resolved'}
    if outcome == 'refused':
        if classification == 'transient':
            return {'same_key': 'recover_refusal', 'new_key': 'only_after_documented_state_change'}
        if classification == 'permanent':
            return {'same_key': 'recover_refusal', 'new_key': 'only_for_corrected_intent'}
        return {'same_key': 'recover_refusal', 'new_key': 'unclassified_requires_review'}
    if outcome == 'request_conflict':
        return {'same_key': 'do_not_reuse', 'new_key': 'only_for_distinct_intent'}
    raise ValueError('unknown outcome')
