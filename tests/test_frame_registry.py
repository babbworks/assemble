"""Transport and discovery vectors for the Assemble convergence lab."""
import base64
import copy
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from assemble.frames import decode_frame, expand_facets
from assemble.identity import Ingress
from assemble.registry import OPERATION_FIELDS, RegistryError, resolve, validate
from assemble.services import Logger, Questions
from assemble.writer import ReferenceWriter

ROOT = Path(__file__).resolve().parents[1]
KERNEL = os.environ.get('ASSEMBLE_REFERENCE_KERNEL')


def frame_bytes(facets=None):
    obj = {'format': 'assemble-json-frame/1', 'atomic': False,
           'capture': {'caller': 'local', 'request_key': 'q', 'source': 'synthetic',
                       'original_base64': base64.b64encode(b'Why?').decode(),
                       'sensitivity': 'public', 'rights': 'self'},
           'facets': [] if facets is None else facets}
    return json.dumps(obj).encode()


class FrameParsing(unittest.TestCase):
    def test_bad_json_duplicate_keys_unknown_fields_and_atomic_fail(self):
        cases = [b'{', b'\xff', b'{"format":"a","format":"b"}',
                 b'{"format":"assemble-json-frame/1","atomic":false,"capture":{},"facets":[],"extra":1}']
        base = json.loads(frame_bytes())
        atomic = copy.deepcopy(base); atomic['atomic'] = True
        bad64 = copy.deepcopy(base); bad64['capture']['original_base64'] = '!!!!'
        extra = copy.deepcopy(base); extra['capture']['profile'] = 'not allowed'
        cases += [json.dumps(x).encode() for x in (atomic, bad64, extra)]
        for raw in cases:
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError): decode_frame(raw)

    def test_json_expansion_matches_independent_facet_proposals(self):
        facets = [{'kind': 'topic', 'value': 'stream', 'assertor': 'lab-principal'},
                  {'kind': 'service', 'value': 'questions', 'assertor': 'lab-principal'}]
        decoded = decode_frame(frame_bytes(facets))
        digest = 'a' * 64
        batch = expand_facets(decoded['facets'], digest, allowed_assertors={'lab-principal'})
        standalone = [expand_facets([facet], digest, allowed_assertors={'lab-principal'})[0]
                      for facet in facets]
        for index, item in enumerate(standalone):
            item['index'] = index
        self.assertEqual(batch, standalone)
        self.assertTrue(all(x['status'] == 'unmapped' and x['proposal']['coordinate'] is None for x in batch))

    def test_registry_operation_contracts_match_declared_table(self):
        pins = json.loads((ROOT / 'registry/pins.json').read_text())
        for name in ('logger', 'questions'):
            result = resolve(ROOT / 'registry' / (name + '.json'), pins[name])
            self.assertEqual((result['status'], result['authority']), ('current', 'none'))
            doc = result['declaration']
            self.assertEqual({x['name'] for x in doc['operations']},
                             {'describe', 'capture', 'capture_frame', 'capture_json_frame', 'list', 'inspect'})
            self.assertTrue(all(set(x) == OPERATION_FIELDS for x in doc['operations']))
            broken = copy.deepcopy(doc); broken['operations'][0].pop('conformance')
            with self.assertRaises(RegistryError): validate(broken)
            broken = copy.deepcopy(doc); broken['operations'][0]['input_types']['profile?'] = 'ambiguous'
            with self.assertRaises(RegistryError): validate(broken)

    def test_structured_support_cannot_claim_grants_or_hide_unmapped_facets(self):
        doc = json.loads((ROOT / 'registry/questions.json').read_text())
        operations = {item['name']: item for item in doc['operations']}
        capture = operations['capture']['support']
        self.assertEqual(capture['implementation'], 'partial_lab')
        self.assertEqual(capture['read'], 'journal')  # retry checks replay the log
        self.assertEqual(capture['coordinates'], [66, 74])
        self.assertEqual(capture['registered_capture_kind'], 'unmapped')
        self.assertEqual(capture['external_digest_capture'], 'refused_by_pinned_kernel')
        frame = operations['capture_json_frame']['support']
        self.assertEqual(frame['facet_assertion'], 'unmapped')
        self.assertFalse(frame['authority_granted'])
        for change in ({'authority_granted': True}, {'coordinates': [True]},
                       {'facet_assertion': 'implemented'}, {'unexpected': 'value'}):
            invalid = copy.deepcopy(doc)
            invalid['operations'][3]['support'].update(change)
            with self.subTest(change=change), self.assertRaises(RegistryError):
                validate(invalid)

    def test_duplicate_registry_json_key_refuses_even_if_hash_matches(self):
        raw = b'{"id":"one","id":"two"}'
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / 'registry.json'; p.write_bytes(raw)
            with self.assertRaises(RegistryError): resolve(p, 'sha256:' + hashlib.sha256(raw).hexdigest())


@unittest.skipUnless(KERNEL, 'set ASSEMBLE_REFERENCE_KERNEL to the pinned lab kernel')
class FrameKernel(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)

    def test_reference_accepts_undeclared_record_only_kind_so_service_does_not_submit_it(self):
        writer = ReferenceWriter(self.temp.name + '/kind-probe', KERNEL)
        service = Questions(writer)
        capture = service.capture(caller='local', request_key='q', source='synthetic',
                                  original=b'Why?', sensitivity='public', rights='self')
        kernel = writer._fold()[0]  # isolated in-memory probe, never appended by Writer
        self.assertNotIn('UNDECLARED-FACET', kernel.boards[writer.board].units)
        def proposed(citation):
            return writer.k.Act('act', writer.stream_principal, writer.board, verb='JOURNAL',
                                phase=writer.k.Phase.INSTANT, stratum=writer.k.Stratum.REPORTED,
                                declared_o=0, cites=(citation,), data={},
                                roles={'s':writer.stream_principal, 'o':capture['record'],
                                       'owner':writer.owner, 'src':'synthetic', 'k':'UNDECLARED-FACET',
                                       'm':{'type':'text', 'value':'stream'}})
        self.assertEqual(kernel.apply(proposed('0' * 64)).code, 603)
        self.assertTrue(kernel.apply(proposed(capture['record'])).accepted)
        outcome = service.capture_frame(caller='local', request_key='q', source='synthetic',
                                        original=b'Why?', sensitivity='public', rights='self',
                                        facets=[{'kind':'topic','value':'stream','assertor':'lab-principal'}])
        self.assertEqual(outcome['facets'][0]['status'], 'unmapped')
        self.assertEqual(outcome['receipt']['facet_acts_submitted'], 0)
        self.assertEqual(len(writer.log.read()), 2)

    def test_json_frame_capture_equals_direct_capture_and_partial_is_explicit(self):
        first = ReferenceWriter(self.temp.name + '/direct', KERNEL, board='synthetic-frame')
        second = ReferenceWriter(self.temp.name + '/frame', KERNEL, board='synthetic-frame')
        direct = Questions(first).capture(caller='local', request_key='q', source='synthetic',
                                          original=b'Why?', sensitivity='public', rights='self')
        facets = [{'kind': 'topic', 'value': 'stream', 'assertor': 'lab-principal'},
                  {'kind': 'grant', 'value': 'owner', 'assertor': 'lab-principal'}]
        result = Questions(second).capture_json_frame(frame_bytes(facets))
        self.assertEqual(result['capture']['record'], direct['record'])
        self.assertEqual([x['status'] for x in result['facets']], ['unmapped', 'refused'])
        self.assertEqual(result['status'], 'partial')
        self.assertEqual(result['receipt']['capture_evidence'], 'durable_act_log')
        self.assertEqual(result['receipt']['facet_evidence'], 'derived_not_durable')
        self.assertEqual(result['receipt']['facet_acts_submitted'], 0)
        self.assertEqual(result['receipt']['vocabulary']['hash'], json.loads((ROOT/'registry/pins.json').read_text())['facets'])
        self.assertEqual(result['receipt']['vocabulary']['authority'], 'none')
        self.assertEqual(len(second.log.read()), 2)

    def test_facet_plans_keep_citation_scope_and_identity_without_granting_or_submitting(self):
        writer = ReferenceWriter(self.temp.name + '/planning', KERNEL)
        service = Questions(writer)
        identity = Ingress('claimant', 'recorder', 'operator:research', 'sector:lab', writer.board)
        common = dict(caller='local', request_key='capture', source='original-source', original=b'Why?',
                      sensitivity='public', rights='self', ingress=identity)
        facets = [{'kind':'topic','value':'stream','assertor':'lab-principal'},
                  {'kind':'service','value':'questions','assertor':'lab-principal'}]
        result = service.capture_frame(**common, facets=facets)
        digest = result['capture']['record']
        self.assertEqual([x['status'] for x in result['facets']], ['unmapped','unmapped'])
        plans = [x['proposal'] for x in result['facets']]
        for plan in plans:
            self.assertEqual(plan['format'], 'assemble-lab/facet-plan-v1')
            self.assertEqual(plan['cites'], [digest])
            self.assertEqual(plan['proposed_roles']['o'], digest)
            self.assertEqual(plan['context']['board'], writer.board)
            self.assertEqual(plan['context']['sector_profile_hash'], writer.profile_hash)
            self.assertEqual(plan['context']['source'], 'original-source')
            self.assertEqual(plan['context']['capture_request_key'], 'capture')
            self.assertEqual(plan['context']['ingress']['value']['claimant'], 'claimant')
            self.assertEqual(plan['context']['ingress']['value']['recorder'], 'recorder')
            self.assertEqual(plan['context']['ingress']['value']['authority'], 'none')
            self.assertIsNone(plan['coordinate'])
            self.assertEqual((plan['bridge'], plan['grant'], plan['facet_request_key'],
                              plan['effect_owner'], plan['submission']),
                             ('unmapped', 'unmapped', 'unmapped', 'unresolved', 'not_submitted'))
        plans[0]['context']['ingress']['value']['claimant'] = 'mutated-by-reader'
        self.assertEqual(plans[1]['context']['ingress']['value']['claimant'], 'claimant')
        retry = service.capture_frame(**common, facets=[facets[1]])
        self.assertEqual(retry['capture']['record'], digest)
        self.assertEqual(retry['facets'][0]['proposal']['cites'], [digest])
        self.assertEqual(len(writer.log.read()), 2)

    def test_untrusted_facet_plan_context_cannot_claim_authentication(self):
        context = {'board':'board', 'sector_profile_hash':'a' * 64, 'ingress_caller':'local',
                   'source':'source', 'capture_request_key':'q', 'vocabulary_hash':'sha256:' + 'b' * 64,
                   'sensitivity':'public', 'rights':'self', 'capture_target_owner':{'state':'configured_board_owner'},
                   'ingress':{'state':'declared_label','value':{'claimant':'a','recorder':'b','operator_stance':'c','sector_profile':'d',
                              'scope_pin':'board','authenticated_principal':'forged',
                              'authentication':'verified','authority':'none'}}}
        with self.assertRaisesRegex(ValueError, 'authentication or scope'):
            expand_facets([], 'a' * 64, allowed_assertors={'lab-principal'}, context=context)
        for field in ('ingress', 'capture_target_owner'):
            absent = copy.deepcopy(context)
            absent['ingress'] = {'state':'not_supplied'}
            absent[field] = None
            with self.subTest(field=field), self.assertRaises(ValueError):
                expand_facets([], 'a' * 64, allowed_assertors={'lab-principal'}, context=absent)

    def test_unknown_capture_has_unknown_receipt_and_never_submits_facet(self):
        writer = ReferenceWriter(self.temp.name + '/uncertain', KERNEL)
        raw = frame_bytes([{'kind':'topic', 'value':'stream', 'assertor':'lab-principal'}])
        with mock.patch.object(writer.log, 'append', side_effect=OSError('interrupted')):
            result = Questions(writer).capture_json_frame(raw)
        self.assertEqual(result['capture']['status'], 'unknown')
        self.assertEqual(result['receipt']['capture_evidence'], 'unknown')
        self.assertEqual(result['receipt']['facet_acts_submitted'], 0)
        self.assertEqual(result['facets'][0]['status'], 'not_attempted')
        retry = Questions(writer).capture_json_frame(raw)
        self.assertEqual(retry['capture']['status'], 'accepted_record_only')
        self.assertEqual(retry['receipt']['capture_evidence'], 'durable_act_log')

    def test_lost_frame_response_after_commit_recovers_capture_without_duplication(self):
        writer = ReferenceWriter(self.temp.name + '/lost', KERNEL)
        raw = frame_bytes([{'kind':'topic', 'value':'stream', 'assertor':'lab-principal'}])
        append = writer.log.append
        def write_then_fail(entry, prior):
            append(entry, prior)
            raise OSError('lost acknowledgement')
        with mock.patch.object(writer.log, 'append', side_effect=write_then_fail):
            first = Questions(writer).capture_json_frame(raw)
        self.assertEqual(first['capture']['status'], 'unknown')
        self.assertEqual(first['receipt']['capture_evidence'], 'unknown')
        retry = Questions(ReferenceWriter(self.temp.name + '/lost', KERNEL)).capture_json_frame(raw)
        self.assertTrue(retry['capture']['replayed_receipt'])
        self.assertEqual(retry['facets'][0]['status'], 'unmapped')
        self.assertEqual(len(writer.records(caller='local')['records']), 1)

    def test_corrupt_frame_cli_cannot_open_a_board(self):
        database = self.temp.name + '/never-opened'
        bad = base64.b64encode(b'{"format":"x","format":"y"}').decode()
        result = subprocess.run([sys.executable, '-m', 'assemble', '--db', database, '--kernel', KERNEL,
                                 'questions', 'capture_json_frame'], input=json.dumps({'frame_base64': bad}),
                                text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(Path(database + '.records').exists())

    def test_cli_exposes_partial_json_frame_outcome(self):
        raw = frame_bytes([{'kind':'service','value':'questions','assertor':'lab-principal'}])
        request = {'frame_base64': base64.b64encode(raw).decode()}
        run = subprocess.run([sys.executable, '-m', 'assemble', '--db', self.temp.name + '/cli',
                              '--kernel', KERNEL, 'questions', 'capture_json_frame'],
                             input=json.dumps(request), text=True, capture_output=True)
        body = json.loads(run.stdout)
        self.assertEqual(run.returncode, 2)
        self.assertFalse(body['ok'])
        self.assertEqual(body['result']['status'], 'partial')
        self.assertEqual(body['result']['capture']['status'], 'accepted_record_only')
        self.assertEqual(body['result']['facets'][0]['status'], 'unmapped')
        self.assertEqual(body['result']['receipt']['facet_acts_submitted'], 0)

    def test_discovery_qualifies_actual_inline_and_external_outcomes(self):
        writer = ReferenceWriter(self.temp.name + '/discovery', KERNEL)
        for service in (Logger(writer), Questions(writer)):
            description = service.describe()['declaration']
            op = next(x for x in description['declaration']['operations'] if x['name'] == 'capture')
            self.assertEqual(op['support']['implementation'], 'partial_lab')
            new = writer.pin['stream_revision'].startswith('f43a4b4')
            self.assertEqual(op['support']['external_digest_capture'], 'record_only_lab' if new else 'refused_by_pinned_kernel')
            common = dict(caller='local', source='synthetic', original=b'Why?')
            accepted = service.capture(request_key=service.form + '-inline', sensitivity='public', rights='self', **common)
            refused = service.capture(request_key=service.form + '-external', **common)
            self.assertEqual(accepted['status'], 'accepted_record_only')
            self.assertEqual((refused['status'], refused['verdict']['code']), ('accepted_record_only',None) if new else ('refused',710))
            self.assertFalse(op['support']['authority_granted'])

    def test_bonjour_style_describe_matches_registry(self):
        w = ReferenceWriter(self.temp.name + '/db', KERNEL)
        for service in (Logger(w), Questions(w)):
            description = service.describe()
            self.assertEqual(description['declaration']['status'], 'current')
            self.assertEqual(set(description['operations']),
                             {x['name'] for x in description['declaration']['declaration']['operations']})
