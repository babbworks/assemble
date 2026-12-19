"""Synthetic freeze re-pin vectors. Skips explicitly if external pins are absent."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from assemble.journal import JournalError, decoded_act
from assemble.reference import (LEGACY_SHA256, PACK_MANIFEST_SHA256, REFERENCE_SHA256,
                                SPEC_SHA256, load_kernel, verify_freeze_pack)
from assemble.services import Logger, Questions
from assemble.registry import RegistryError, resolve, validate
from assemble.writer import ReferenceWriter

FREEZE = os.environ.get('ASSEMBLE_FREEZE_REFERENCE_KERNEL')
LEGACY = os.environ.get('ASSEMBLE_LEGACY_REFERENCE_KERNEL')
PACK = os.environ.get('ASSEMBLE_FREEZE_PACK')
LEGACY_ASSEMBLE = os.environ.get('ASSEMBLE_LEGACY_ASSEMBLE')


@unittest.skipUnless(FREEZE and PACK, 'set ASSEMBLE_FREEZE_REFERENCE_KERNEL and ASSEMBLE_FREEZE_PACK')
class FreezeRepin(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.path = str(Path(self.tmp.name) / 'cache.sqlite')
        self.writer = ReferenceWriter(self.path, FREEZE)
        self.questions = Questions(self.writer)

    def capture(self, key, raw, **kw):
        return self.questions.capture(caller='local', request_key=key, source='synthetic-source', original=raw, **kw)

    def test_freeze_pack_manifest_and_kernel_spec_hashes(self):
        result = verify_freeze_pack(PACK)
        self.assertEqual(result['verified_entries'], 58)
        self.assertEqual(result['kernel_sha256'], REFERENCE_SHA256)
        self.assertEqual(result['spec_sha256'], SPEC_SHA256)
        self.assertEqual(result['manifest_sha256'], PACK_MANIFEST_SHA256)
        self.assertEqual(hashlib.sha256(Path(FREEZE).read_bytes()).hexdigest(), REFERENCE_SHA256)
        self.assertEqual(self.writer.pin['history'], 'reference-canonical-order-dag-v1')

    def test_unpinned_kernel_is_refused_before_execution(self):
        marker = Path(self.tmp.name) / 'executed'
        module = Path(self.tmp.name) / 'untrusted.py'
        module.write_text("from pathlib import Path\nPath(" + repr(str(marker)) + ").write_text('executed')\n")
        with self.assertRaisesRegex(ValueError, 'hash mismatch'):
            load_kernel(str(module))
        self.assertFalse(marker.exists())

    def test_pack_verification_rejects_modified_manifest_or_listed_spec(self):
        root = Path(PACK).resolve()
        original = Path.read_bytes
        for target in (root / 'MANIFEST.sha256', root / 'spec/gen-spec-2.md'):
            def damaged(path):
                data = original(path)
                return data + b'\nchanged' if path == target else data
            with self.subTest(target=target.name), mock.patch.object(Path, 'read_bytes', damaged):
                with self.assertRaises(ValueError):
                    verify_freeze_pack(str(root))

    def test_tagged_external_preserves_exact_bytes_and_source_on_replay(self):
        for key, raw, sensitivity, rights in [('binary', b'\x00\xff\r\n', 'private', 'self'),
                                               ('third-party', b'Exact third-party?', 'public', 'third-party'),
                                               ('long', b'a' * 1025, 'unknown', 'unknown')]:
            with self.subTest(key=key):
                result = self.capture(key, raw, sensitivity=sensitivity, rights=rights)
                self.assertEqual((result['status'], result['storage']), ('accepted_record_only', 'external'))
                self.assertTrue(result['artifact'].startswith('sha256:'))
                stored = self.questions.inspect(caller='local', record=result['record'])
                self.assertEqual(stored['original'], raw)
                self.assertEqual(stored['record']['source'], 'synthetic-source')
                frame = self.writer.log.read()[-1]
                act = json.loads(decoded_act(frame['act_base64']))
                self.assertEqual(act['roles']['m'], {'type': 'digest', 'value': result['artifact']})
                self.assertNotIn(raw, decoded_act(frame['act_base64']))
        reopened = Questions(ReferenceWriter(self.path, FREEZE))
        self.assertEqual(len(reopened.list(caller='local')['records']), 3)

    def test_missing_and_corrupt_material_are_distinct(self):
        missing = self.capture('missing', b'non-inline-1', sensitivity='private')
        corrupt = self.capture('corrupt', b'non-inline-2', sensitivity='private')
        self.writer.material._path(missing['artifact']).unlink()
        self.writer.material._path(corrupt['artifact']).write_bytes(b'modified')
        for item, state in ((missing, 'missing'), (corrupt, 'corrupt')):
            with self.subTest(state=state):
                inspected = self.questions.inspect(caller='local', record=item['record'])
                self.assertEqual(inspected['material']['state'], state)
                self.assertNotIn('original', inspected)

    def test_third_party_rights_label_does_not_claim_consent_or_authentication(self):
        result = self.capture('third', b'third-party synthetic', sensitivity='private', rights='third-party')
        self.assertEqual(result['status'], 'accepted_record_only')
        act = json.loads(decoded_act(self.writer.log.read()[-1]['act_base64']))
        self.assertEqual(act['data']['provenance_policy']['rights'], 'third-party')
        self.assertIsNone(act['data']['provenance_policy']['ingress'])
        self.assertNotIn('consent', act['data']['kernel_checked'])
        with self.assertRaises(PermissionError):
            self.questions.inspect(caller='other', record=result['record'])
        # The local matching label is not authentication or proof of consent.
        self.assertEqual(self.questions.inspect(caller='local', record=result['record'])['original'], b'third-party synthetic')

    def test_refused_external_preserves_actual_verdict_and_orphan(self):
        k = self.writer.k; previous = k.Kernel._interval_citation_checks
        def refuse(kernel, act, board):
            if act.kind == 'act': return k.Verdict.refuse(603, 'synthetic phase refusal')
            return previous(kernel, act, board)
        with mock.patch.object(k.Kernel, '_interval_citation_checks', refuse):
            result = self.capture('refused', b'private material', sensitivity='private')
        self.assertEqual((result['status'], result['verdict']['code']), ('refused', 603))
        self.assertEqual(self.questions.list(caller='local')['records'], [])
        self.assertEqual(len(self.writer.orphan_candidates(caller='local')), 1)
        again = self.capture('refused', b'private material', sensitivity='private')
        self.assertTrue(again['replayed_receipt'])
        self.assertEqual(again['verdict'], result['verdict'])

    @unittest.skipUnless(LEGACY, 'set ASSEMBLE_LEGACY_REFERENCE_KERNEL to compare history versions')
    def test_independent_permutations_follow_each_pinned_history_rule(self):
        def pair(kernel_path, suffix):
            left = ReferenceWriter(str(Path(self.tmp.name) / (suffix + '-left')), kernel_path, board='same-synthetic-board')
            right = ReferenceWriter(str(Path(self.tmp.name) / (suffix + '-right')), kernel_path, board='same-synthetic-board')
            def write(w, key, text):
                return Questions(w).capture(caller='local', request_key=key, source='synthetic', original=text,
                                            sensitivity='public', rights='self')
            a = write(left, 'a', b'A?'); b = write(left, 'b', b'B?')
            b2 = write(right, 'b', b'B?'); a2 = write(right, 'a', b'A?')
            self.assertEqual((a['record'], b['record']), (a2['record'], b2['record']))
            self.assertNotEqual(left.log.path.read_bytes(), right.log.path.read_bytes())
            return left.records(caller='local')['history_digest'], right.records(caller='local')['history_digest']
        new_left, new_right = pair(FREEZE, 'freeze')
        old_left, old_right = pair(LEGACY, 'legacy')
        self.assertEqual(new_left, new_right)  # canonical order of these independent acts
        self.assertNotEqual(old_left, old_right)  # old pin attests arrival order

    def test_external_crash_boundaries_and_recovery(self):
        raw = b'private synthetic material'
        with mock.patch.object(self.writer.log, 'append', side_effect=OSError('before append')):
            outcome = self.capture('before', raw, sensitivity='private')
        self.assertEqual((outcome['status'], outcome['stage']), ('unknown', 'act_append'))
        self.assertEqual(len(self.writer.orphan_candidates(caller='local')), 1)
        recovered = self.capture('before', raw, sensitivity='private')
        self.assertEqual(recovered['status'], 'accepted_record_only')
        self.assertEqual(self.questions.inspect(caller='local', record=recovered['record'])['original'], raw)
        append = self.writer.log.append
        def after_commit(entry, prior):
            append(entry, prior)
            raise OSError('lost response')
        with mock.patch.object(self.writer.log, 'append', side_effect=after_commit):
            outcome = self.capture('after', b'another private original', sensitivity='private')
        self.assertEqual(outcome['status'], 'unknown')
        retry = self.capture('after', b'another private original', sensitivity='private')
        self.assertTrue(retry['replayed_receipt'])
        self.assertEqual(len(self.questions.list(caller='local')['records']), 2)

    def test_material_write_failure_precedes_act_and_retry_is_safe(self):
        with mock.patch.object(self.writer.material, 'put', side_effect=OSError('synthetic material write failure')):
            with self.assertRaises(OSError):
                self.capture('material-failure', b'private synthetic content', sensitivity='private')
        self.assertEqual(len(self.writer.log.read()), 1)  # genesis only
        self.assertEqual(self.writer.attempts.read(), [])
        retry = self.capture('material-failure', b'private synthetic content', sensitivity='private')
        self.assertEqual(retry['status'], 'accepted_record_only')
        self.assertEqual(self.questions.inspect(caller='local', record=retry['record'])['original'],
                         b'private synthetic content')

    def test_registry_reports_new_pin_without_conflating_facet_support(self):
        for service in (Logger(self.writer), self.questions):
            desc = service.describe()['declaration']
            self.assertEqual((desc['status'], desc['authority']), ('current', 'none'))
            ops = {x['name']: x['support'] for x in desc['declaration']['operations']}
            self.assertEqual(ops['capture']['external_digest_capture'], 'record_only_lab')
            self.assertEqual(ops['capture_frame']['facet_assertion'], 'unmapped')
            self.assertEqual(ops['capture']['registered_capture_kind'], 'unmapped')

    def test_new_registry_staleness_and_facet_claims_fail_closed(self):
        registry = Path(__file__).resolve().parents[1] / 'registry'
        pins = json.loads((registry / 'pins.json').read_text())
        key = 'questions-f43a4b4'
        data = (registry / (key + '.json')).read_bytes()
        candidate = Path(self.tmp.name) / 'declaration.json'
        candidate.write_bytes(data)
        self.assertEqual(resolve(candidate, pins[key])['status'], 'current')
        candidate.write_bytes(data + b' ')
        stale = resolve(candidate, pins[key])
        self.assertEqual((stale['status'], stale['authority']), ('stale', 'none'))
        self.assertNotIn('declaration', stale)
        document = json.loads(data)
        frame = next(x for x in document['operations'] if x['name'] == 'capture_frame')
        frame['support']['facet_assertion'] = 'implemented'
        with self.assertRaises(RegistryError): validate(document)

    @unittest.skipUnless(LEGACY, 'set ASSEMBLE_LEGACY_REFERENCE_KERNEL to test old-log isolation')
    def test_legacy_and_new_logs_remain_separate_and_replay_under_own_pins(self):
        old_path = str(Path(self.tmp.name) / 'legacy.sqlite')
        old = ReferenceWriter(old_path, LEGACY, board='synthetic-old')
        q = Questions(old)
        first = q.capture(caller='local', request_key='q', source='synthetic', original=b'Old?', sensitivity='public', rights='self')
        act_before = old.log.path.read_bytes(); attempts_before = old.attempts.path.read_bytes()
        with self.assertRaises(JournalError):
            ReferenceWriter(old_path, FREEZE, board='synthetic-old')
        self.assertEqual(old.log.path.read_bytes(), act_before)
        self.assertEqual(old.attempts.path.read_bytes(), attempts_before)
        reopened = Questions(ReferenceWriter(old_path, LEGACY, board='synthetic-old'))
        retry = reopened.capture(caller='local', request_key='q', source='synthetic', original=b'Old?', sensitivity='public', rights='self')
        self.assertEqual(retry['record'], first['record'])
        self.assertTrue(retry['replayed_receipt'])
        self.assertEqual(old.pin['kernel_sha256'], LEGACY_SHA256)
        self.assertNotEqual(old.pin['history'], self.writer.pin['history'])

    @unittest.skipUnless(LEGACY and LEGACY_ASSEMBLE, 'set legacy kernel and exact base checkout')
    def test_log_created_by_base_commit_replays_without_reinterpretation(self):
        revision = subprocess.run(['git', '-C', LEGACY_ASSEMBLE, 'rev-parse', 'HEAD'],
                                  text=True, capture_output=True, check=True).stdout.strip()
        self.assertEqual(revision, 'a61e8239e85f1e3101e6a77fc676e340873d0d04')
        db = str(Path(self.tmp.name) / 'base-created.sqlite')
        script = """
import json, sys
from assemble.writer import ReferenceWriter
from assemble.services import Questions
w=ReferenceWriter(sys.argv[1],sys.argv[2],board='synthetic-from-base')
r=Questions(w).capture(caller='local',request_key='q',source='synthetic',original=b'Original?',sensitivity='public',rights='self')
print(json.dumps({'record':r['record'],'pin':w.pin if hasattr(w,'pin') else None}))
"""
        env = dict(os.environ, PYTHONPATH=LEGACY_ASSEMBLE, PYTHONDONTWRITEBYTECODE='1')
        base = subprocess.run([sys.executable, '-c', script, db, LEGACY], cwd=LEGACY_ASSEMBLE,
                              env=env, text=True, capture_output=True, check=True)
        expected = json.loads(base.stdout)['record']
        root = Path(db + '.records')
        acts_before = (root / 'acts.log').read_bytes()
        attempts_before = (root / 'attempts.log').read_bytes()
        newer = Questions(ReferenceWriter(db, LEGACY, board='synthetic-from-base'))
        replay = newer.capture(caller='local',request_key='q',source='synthetic',original=b'Original?',
                               sensitivity='public',rights='self')
        self.assertEqual(replay['record'], expected)
        self.assertTrue(replay['replayed_receipt'])
        self.assertEqual((root / 'acts.log').read_bytes(), acts_before)
        self.assertEqual((root / 'attempts.log').read_bytes(), attempts_before)
        with self.assertRaises(JournalError):
            ReferenceWriter(db, FREEZE, board='synthetic-from-base')
        self.assertEqual((root / 'acts.log').read_bytes(), acts_before)
        self.assertEqual((root / 'attempts.log').read_bytes(), attempts_before)

    def test_plain_and_category_kind_paths_do_not_qualify_facet_bridge(self):
        # The separate process imports only files verified against the pinned pack.
        script = r'''
import json, sys
from assemble.reference import verify_freeze_pack
from pathlib import Path
pack=Path(sys.argv[1]); verify_freeze_pack(str(pack))
sys.path.insert(0, str(pack/'conformance'))
from stream_kernel.kernel import Act,Kernel,Phase,Scope,Stratum,OPEN,act_digest
from stream_kernel.category_kernel import CategoryKernel
D={'horizon':'standing-with-review','reason_relation':'serves','purpose':'synthetic','pace':'on-demand','suspension_mode':'holding','owner':'root','horizon_deadline':OPEN,'owner_grant':{'actions':{OPEN},'scope':Scope(OPEN,OPEN,'probe',OPEN,OPEN),'placement':OPEN}}
results={}
for name,klass in [('plain',Kernel),('category',CategoryKernel)]:
 k=klass(); assert k.apply(Act('genesis','root','probe',data=D)).accepted
 gid=next(iter(k.grants)); definitions=[]
 stranger=k.apply(Act('define_kind','stranger','probe',data={'name':'not-authorized','unit':'record','axes':None}))
 orphan=k.apply(Act('define_kind','root','probe',grant_id=gid,data={'name':'orphan.branch','unit':'record','axes':None}))
 for kind in ['assemble.capture','assemble.capture.question','topic','service','sensitivity']:
  verdict=k.apply(Act('define_kind','root','probe',grant_id=gid,data={'name':kind,'unit':'record','axes':None}))
  definitions.append({'kind':kind,'accepted':verdict.accepted,'code':verdict.code})
 def fact(kind,text,cites=(),target='item'):
  return Act('act','root','probe',verb='JOURNAL',phase=Phase.INSTANT,stratum=Stratum.REPORTED,declared_o=0,cites=cites,roles={'s':'root','o':target,'owner':'root','src':'source','k':kind,'m':{'type':'text','value':text}})
 capture=k.apply(fact('assemble.capture.question','Why?')); capture_id=act_digest(k.history[-1])
 facets=[k.apply(fact(kind,value,(capture_id,),capture_id)).accepted for kind,value in [('topic','stream'),('service','questions'),('sensitivity','private')]]
 phantom=k.apply(fact('undeclared','other',(capture_id,),capture_id)); missing=k.apply(fact('topic','missing',('0'*64,)))
 replay_equal=None
 if name=='category':
  restored=CategoryKernel.replay(k.history,mode='enforced')
  replay_equal=(restored.history_digest()==k.history_digest() and restored.effect_digest()==k.effect_digest())
 results[name]={'definitions':definitions,'stranger_code':stranger.code,'orphan_accepted':orphan.accepted,'capture_accepted':capture.accepted,'facets_accepted':facets,'phantom_accepted':phantom.accepted,'missing_citation_code':missing.code,'units':k.boards['probe'].units,'replay_equal':replay_equal}
print(json.dumps(results))
'''
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        result = subprocess.run([sys.executable, '-c', script, PACK], text=True, capture_output=True, env=env, check=True)
        value = json.loads(result.stdout)
        self.assertTrue(all(not x['accepted'] and x['code'] == 712 for x in value['plain']['definitions']))
        self.assertTrue(all(x['accepted'] for x in value['category']['definitions']))
        self.assertEqual(value['plain']['stranger_code'], 702)
        self.assertEqual(value['category']['stranger_code'], 702)
        self.assertFalse(value['plain']['orphan_accepted'])
        self.assertTrue(value['category']['orphan_accepted'])
        self.assertTrue(value['category']['capture_accepted'])
        self.assertEqual(value['category']['facets_accepted'], [True, True, True])
        self.assertTrue(value['category']['replay_equal'])
        self.assertTrue(value['plain']['phantom_accepted'])
        self.assertTrue(value['category']['phantom_accepted'])
        self.assertEqual(value['plain']['missing_citation_code'], 603)
        self.assertEqual(value['category']['missing_citation_code'], 603)
        self.assertIn('topic', value['category']['units'])
        # No kind-tree refinement enforcement or qualified facet bridge follows from these probes.
