# Stream r2 behavior probes for Assemble

Captured 1 December 2026 by Codex. These are isolated synthetic API probes supporting the [Reader assessment](STREAM-APPLICABILITY-AND-READER.md). They ran against Stream commit `2e8acaecd5c1be37bdad68f303e6ff434b730042`, Python r2, using temporary logs and local policy resources. The later lab overlay was excluded from the probe import path.

The source below is retained as documentation. Save it to a temporary Python file and pass the inspected Stream checkout's `reader/python` directory as its first argument. It requires Python 3 and the pinned external Stream checkout. It makes no network calls and creates its log files inside an automatically removed temporary directory. The checked-out Stream source should be inspected before running it.

```sh
python3 probe.py /path/to/stream/reader/python
```

```python
"""Synthetic behavior probes against the pinned Stream r2 checkout."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from stream01b.logfile import LogFile

ROOT = 'actor:owner'
results = []

def fields(relation, subject, obj, value=None, **extra):
    data = dict(R=relation, D=0, M=0, phase='instant', rec=ROOT, s=subject, o=obj)
    if value is not None:
        data['k' if relation == 'may' else 'm'] = value
    data.update(extra)
    return data

with tempfile.TemporaryDirectory() as folder:
    def log(name):
        obj = LogFile(Path(folder) / (name + '.log'))
        obj.init(ROOT, log_name='log:' + name, t0=1_000_000)
        return obj

    def add(obj, data):
        return obj.append([data])[0]

    obj = log('structured')
    payload = {'schema': 'assemble.contract/v0', 'revision': 1, 'output': 'release-note', 'acceptance': ['reviewed-inputs']}
    res = add(obj, fields('is', 'contract:monthly-r1', 'thing:definition', payload))
    replay, _ = obj.reader()
    assert res.accepted and replay.reg['auth'][('contract:monthly-r1', 'thing:definition')] == payload
    results.append({'probe': 'structured-contract', 'accepted': res.accepted, 'replayed_payload_equal': True})

    obj = log('pending')
    proposal = add(obj, fields('is', 'contract:monthly-r1', 'thing:adoption', 'adopted', M=1))
    before = obj.reader()[0]
    settlement = add(obj, fields('is', 'contract:monthly-r1', 'thing:adoption', 'adopted', cites=proposal.pos))
    after = obj.reader()[0]
    assert proposal.accepted and ('contract:monthly-r1', 'thing:adoption') not in before.reg['auth']
    assert settlement.accepted and after.reg['auth'][('contract:monthly-r1', 'thing:adoption')] == 'adopted'
    results.append({'probe': 'propose-then-settle', 'pending_changed_property': False, 'settlement_changed_property': True})

    obj = log('report')
    add(obj, fields('is', 'decision:join-1', 'thing:disposition', 'proposed'))
    add(obj, fields('may', 'actor:worker', 'log:report', ['record']))
    denied = add(obj, fields('is', 'decision:join-1', 'thing:disposition', 'accepted', rec='actor:worker'))
    report = add(obj, fields('is', 'decision:join-1', 'thing:disposition', 'accepted', rec='actor:worker', src='principal:worker-source'))
    state = obj.reader()[0]
    assert not denied.accepted and denied.code == 705 and report.accepted, (denied, report)
    assert state.reg['auth'][('decision:join-1', 'thing:disposition')] == 'proposed'
    assert state.reg['obs'][('decision:join-1', 'thing:disposition')] == 'accepted'
    results.append({'probe': 'worker-report-versus-decision', 'enacted_refusal': denied.code, 'reported_accepted': report.accepted, 'authoritative_disposition': 'proposed'})

    obj = log('stale')
    add(obj, fields('is', 'store:baseline', 'thing:hash', 'baseline-b'))
    stale = add(obj, fields('is', 'decision:join-1', 'thing:review', {'disposition': 'accepted', 'baseline': 'baseline-a'}))
    assert stale.accepted
    results.append({'probe': 'stale-baseline-decision', 'accepted_by_kernel': stale.accepted, 'baseline_check_required': True})

    obj = log('interval')
    begin = add(obj, fields('is', 'attempt:run-1', 'thing:outcome', 'working', phase='begin'))
    end = add(obj, fields('is', 'attempt:run-1', 'thing:outcome', 'failed', phase='end', cites=begin.pos))
    assert end.accepted and obj.reader()[0].reg['auth'][('attempt:run-1', 'thing:outcome')] == 'failed'
    results.append({'probe': 'failed-attempt-end', 'accepted': end.accepted, 'outcome': 'failed'})

    obj = log('retry')
    add(obj, fields('to', 'outside:budget', 'book:available', '100', k='unit:credit'))
    transfer = fields('to', 'book:available', 'book:spent', '10', k='unit:credit', reason='same-request')
    first, second = add(obj, transfer), add(obj, transfer)
    balance = obj.reader()[0].balances()['book:available/credit']
    assert first.accepted and second.accepted and balance == 80
    results.append({'probe': 'duplicate-command', 'both_accepted': True, 'remaining': str(balance)})

    obj = log('undo')
    add(obj, fields('is', 'contract:monthly', 'thing:current', 'r1'))
    revision = add(obj, fields('is', 'contract:monthly', 'thing:current', 'r2'))
    undone = add(obj, fields('is', 'contract:monthly', 'thing:current', 'r2', D=1, cites=revision.pos))
    value = obj.reader()[0].reg['auth'][('contract:monthly', 'thing:current')]
    assert undone.accepted and value is None
    results.append({'probe': 'undo-property', 'accepted': True, 'current_after_undo': value})

    obj = log('containment')
    forward = add(obj, fields('in', 'boundary:a', 'boundary:b'))
    back = add(obj, fields('in', 'boundary:b', 'boundary:a'))
    assert forward.accepted and back.accepted
    results.append({'probe': 'containment-cycle', 'both_accepted': True})

    obj = log('recorded-identity')
    add(obj, fields('is', 'decision:join-1', 'thing:disposition', 'proposed'))
    claim = add(obj, fields('is', 'decision:join-1', 'thing:disposition', 'accepted', rec=ROOT))
    assert claim.accepted
    results.append({'probe': 'identity-assertion', 'root_named_in_input_accepted': claim.accepted, 'credential_required_by_api': False})

print(json.dumps({'stream_base': '2e8acaecd5c1be37bdad68f303e6ff434b730042', 'reader': 'python/r2', 'synthetic_only': True, 'probes': results}, indent=2))
```

The captured results follow. Every assertion in the probe completed. These results describe the reference API behavior and do not qualify a deployed service.

```json
{
  "stream_base": "2e8acaecd5c1be37bdad68f303e6ff434b730042",
  "reader": "python/r2",
  "synthetic_only": true,
  "probes": [
    {
      "probe": "structured-contract",
      "accepted": true,
      "replayed_payload_equal": true
    },
    {
      "probe": "propose-then-settle",
      "pending_changed_property": false,
      "settlement_changed_property": true
    },
    {
      "probe": "worker-report-versus-decision",
      "enacted_refusal": 705,
      "reported_accepted": true,
      "authoritative_disposition": "proposed"
    },
    {
      "probe": "stale-baseline-decision",
      "accepted_by_kernel": true,
      "baseline_check_required": true
    },
    {
      "probe": "failed-attempt-end",
      "accepted": true,
      "outcome": "failed"
    },
    {
      "probe": "duplicate-command",
      "both_accepted": true,
      "remaining": "80"
    },
    {
      "probe": "undo-property",
      "accepted": true,
      "current_after_undo": null
    },
    {
      "probe": "containment-cycle",
      "both_accepted": true
    },
    {
      "probe": "identity-assertion",
      "root_named_in_input_accepted": true,
      "credential_required_by_api": false
    }
  ]
}
```
