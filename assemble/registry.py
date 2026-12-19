"""File-first capability discovery. No registry result conveys authority."""
import hashlib
import json
from pathlib import Path


class RegistryError(ValueError):
    pass


DECLARATION_FIELDS = frozenset({'id', 'version', 'standing', 'purpose', 'maintainer', 'operations'})
OPERATION_FIELDS = frozenset({'name', 'version', 'intent', 'input', 'input_types', 'outcomes',
                              'scope', 'identities', 'dependencies', 'records', 'effect',
                              'retry_concurrency', 'data_handling', 'conformance', 'failures', 'output_types', 'support'})
TEXT_FIELDS = OPERATION_FIELDS - {'input', 'input_types', 'outcomes', 'dependencies', 'output_types', 'support'}


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise RegistryError('duplicate declaration key')
        result[key] = value
    return result


def resolve(path, expected_hash):
    if not isinstance(expected_hash, str) or len(expected_hash) != 71 or not expected_hash.startswith('sha256:') or any(c not in '0123456789abcdef' for c in expected_hash[7:]):
        raise RegistryError('expected sha256-tagged digest required')
    try:
        raw = Path(path).read_bytes()
    except FileNotFoundError:
        return {'status': 'missing', 'authority': 'none'}
    actual = 'sha256:' + hashlib.sha256(raw).hexdigest()
    if actual != expected_hash:
        return {'status': 'stale', 'expected_hash': expected_hash, 'actual_hash': actual, 'authority': 'none'}
    try:
        doc = json.loads(raw, object_pairs_hook=_unique_pairs)
    except (ValueError, UnicodeError) as exc:
        raise RegistryError('invalid registry JSON') from exc
    validate(doc)
    return {'status': 'current', 'hash': actual, 'declaration': doc, 'authority': 'none'}


def _strings(items):
    return isinstance(items, list) and all(isinstance(x, str) and x.strip() for x in items)


def validate(doc):
    if not isinstance(doc, dict) or set(doc) != DECLARATION_FIELDS:
        raise RegistryError('invalid declaration fields')
    if not all(isinstance(doc[k], str) and doc[k].strip() for k in DECLARATION_FIELDS - {'operations'}):
        raise RegistryError('declaration identifiers and purpose required')
    if doc['standing'] != 'lab' or not isinstance(doc['operations'], list) or not doc['operations']:
        raise RegistryError('lab operations required')
    seen = set()
    for item in doc['operations']:
        if not isinstance(item, dict) or set(item) != OPERATION_FIELDS:
            raise RegistryError('invalid operation declaration fields')
        if not all(isinstance(item[k], str) and item[k].strip() for k in TEXT_FIELDS):
            raise RegistryError('operation descriptions required')
        if item['name'] in seen:
            raise RegistryError('unique operation name required')
        if any(not _strings(item[k]) for k in ('input', 'outcomes', 'dependencies')) or not item['outcomes']:
            raise RegistryError('inputs, outcomes and dependencies must be string lists')
        if len(set(item['input'])) != len(item['input']) or len(set(item['outcomes'])) != len(item['outcomes']):
            raise RegistryError('duplicate input or outcome')
        types = item['input_types']
        if not isinstance(types, dict) or any(not isinstance(k, str) or not k.strip('?') or not isinstance(v, str) or not v.strip() for k, v in types.items()):
            raise RegistryError('named input types required')
        if set(item['input']) != {key for key in types if not key.endswith('?')}:
            raise RegistryError('required inputs and input types disagree')
        outputs = item['output_types']
        if (not isinstance(outputs, dict) or set(outputs) != set(item['outcomes'])
                or any(not isinstance(v, str) or not v.strip() for v in outputs.values())):
            raise RegistryError('outcomes and output types disagree')
        support = item['support']
        choices = {'implementation': {'available_lab', 'partial_lab'},
                   'read': {'none', 'registry', 'journal'},
                   'stream_write': {'none', 'reported_capture_candidate'},
                   'registered_capture_kind': {'not_applicable', 'unmapped'},
                   'facet_assertion': {'not_applicable', 'unmapped'},
                   'external_digest_capture': {'not_applicable', 'refused_by_pinned_kernel', 'record_only_lab'},
                   'authentication': {'none_for_discovery', 'label_only'}}
        if not isinstance(support, dict) or set(support) != set(choices) | {'coordinates', 'authority_granted'}:
            raise RegistryError('invalid structured support fields')
        if any(not isinstance(support[key], str) or support[key] not in values for key, values in choices.items()):
            raise RegistryError('invalid structured support value')
        coordinates = support['coordinates']
        if (not isinstance(coordinates, list) or any(type(c) is not int or not 0 <= c <= 127 for c in coordinates)
                or len(set(coordinates)) != len(coordinates) or support['authority_granted'] is not False):
            raise RegistryError('invalid coordinates or authority claim')
        if ((support['stream_write'] == 'none') != (not coordinates)
                or (support['facet_assertion'] == 'unmapped' and support['stream_write'] == 'none')):
            raise RegistryError('inconsistent Stream support')
        if any(key.rstrip('?') == 'profile' for key in types) or 'profile' in item['input']:
            raise RegistryError('bare profile is not a schema field')
        seen.add(item['name'])
