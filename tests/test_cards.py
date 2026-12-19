"""Card-convergence lab vectors; not Stream conformance."""
import hashlib
import json
import os
from pathlib import Path
import tempfile
import subprocess
import sys
from unittest import mock
import unittest

from assemble.bridge import compile_capture, fingerprint, flatten_data, plan, validate_act_schema
from assemble.frames import expand_facets
from assemble.identity import Ingress
from assemble.registry import RegistryError, resolve, validate
from assemble.retry import guidance
from assemble.services import Questions
from assemble.writer import ReferenceWriter

KERNEL = os.environ.get('ASSEMBLE_REFERENCE_KERNEL')
ROOT = Path(__file__).resolve().parents[1]


class CardsSchema(unittest.TestCase):
    def test_ingress_labels_do_not_assert_authentication_or_grants(self):
        identity = Ingress('claim', 'record', 'operator', 'sector', 'scope').describe()
        self.assertIsNone(identity['authenticated_principal'])
        self.assertEqual((identity['authentication'], identity['authority']), ('label-only', 'none'))
        with self.assertRaises(ValueError):
            Ingress('claim', 'record', 'operator', 'sector', 'scope', authenticated_principal='fake')
        with self.assertRaises(TypeError):
            Ingress(claimant='a', recorder='b', operator_stance='c', profile='d', scope_pin='e')

    def test_refusal_retry_policy_requires_evidence_and_does_not_retry_unknown(self):
        self.assertEqual(guidance('refused', classification='transient')['new_key'], 'only_after_documented_state_change')
        self.assertEqual(guidance('refused', classification='permanent')['new_key'], 'only_for_corrected_intent')
        self.assertEqual(guidance('refused')['new_key'], 'unclassified_requires_review')
        self.assertEqual(guidance('unknown')['new_key'], 'do_not_issue_until_resolved')
        self.assertEqual(guidance('accepted_record_only')['same_key'], 'recover_receipt')

    def test_registry_pins_staleness_and_no_authority(self):
        pins=json.loads((ROOT/'registry/pins.json').read_text())
        raw=(ROOT/'registry/questions.json').read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'questions.json'; p.write_bytes(raw)
            current=resolve(p,pins['questions'])
            self.assertEqual((current['status'],current['authority']),('current','none'))
            p.write_bytes(raw+b' ')
            self.assertEqual(resolve(p,pins['questions'])['status'],'stale')
            p.unlink()
            self.assertEqual(resolve(p,pins['questions'])['status'],'missing')
        broken=json.loads(raw); broken['operations'][0]['input']=['profile']
        with self.assertRaises(RegistryError): validate(broken)

    def test_facet_shape_vocabulary_cardinality_assertor(self):
        source='a'*64
        f=[{'kind':'topic','value':'stream','assertor':'lab-principal'},
           {'kind':'sensitivity','value':'private','assertor':'lab-principal'},
           {'kind':'sensitivity','value':'public','assertor':'lab-principal'},
           {'kind':'grant','value':'root','assertor':'lab-principal'},
           {'kind':'service','value':'questions','assertor':'someone-else'},
           {'kind':[],'value':'questions','assertor':'lab-principal'}]
        result=expand_facets(f,source,allowed_assertors={'lab-principal'})
        self.assertEqual([x['status'] for x in result],['unmapped','unmapped','refused','refused','refused','refused'])
        self.assertEqual([x.get('reason') for x in result[2:]], ['sensitivity_cardinality','undeclared_kind','undeclared_assertor','facet_shape'])
        self.assertEqual(result[0]['proposal']['citation'],source)
        self.assertEqual(result,expand_facets(f,source,allowed_assertors={'lab-principal'}))

    def test_snapshot_is_namespaced_and_withheld_titles_are_redacted(self):
        import csv
        folder=ROOT/'tracking/research-snapshot'
        self.assertIn('historical review snapshot', (folder/'README.md').read_text())
        with (folder/'sources.csv').open(newline='') as f:
            source_ids={row['id'] for row in csv.DictReader(f)}
        for path in folder.glob('*.csv'):
            if path.name in ('index.csv','areas.csv'): continue
            with path.open(newline='') as f: rows=list(csv.DictReader(f))
            self.assertTrue(all(row['id'].startswith('ASR-') for row in rows),path.name)
            if rows and 'source_id' in rows[0]:
                self.assertTrue(all(not row['source_id'] or row['source_id'] in source_ids for row in rows),path.name)
            if path.name=='sources.csv':
                self.assertTrue(all(row['title']=='Withheld local source' for row in rows if row['location']=='not included in public snapshot'))


@unittest.skipUnless(KERNEL,'set ASSEMBLE_REFERENCE_KERNEL to the pinned lab kernel')
class CardsKernel(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.w=ReferenceWriter(self.tmp.name+'/cache',KERNEL); self.q=Questions(self.w)

    def test_explicit_shared_synthetic_board_serves_both_services(self):
        from assemble.services import Logger
        path=self.tmp.name+'/shared'
        writer=ReferenceWriter(path,KERNEL,board='synthetic-babb-work')
        common=dict(caller='local',source='test',sensitivity='public',rights='self')
        q=Questions(writer).capture(request_key='q',original=b'Why?',**common)
        a=Logger(ReferenceWriter(path,KERNEL,board='synthetic-babb-work')).capture(request_key='a',original=b'Working',**common)
        self.assertEqual((q['status'],a['status']),('accepted_record_only','accepted_record_only'))
        self.assertEqual(len(writer.records(caller='local')['records']),2)
        with self.assertRaises(RuntimeError): ReferenceWriter(path,KERNEL,board='other')

    def test_plain_pinned_kernel_cannot_declare_capture_kind(self):
        kernel=self.w._fold()[0]
        gid=next(iter(kernel.grants))
        act=self.w.k.Act('define_kind','root',self.w.board,grant_id=gid,
                         data={'name':'assemble.capture','unit':'record','axes':None})
        verdict=kernel.apply(act)
        self.assertEqual(verdict.code,712)
        self.assertIn('plain kernel',verdict.clause)

    def test_tagged_digest_reaches_kernel_unchanged_and_is_refused(self):
        p=plan(actor=self.w.stream_principal,ingress_caller='local',source='test',request_key='x',form='question',body=b'private',board=self.w.board,profile_hash=self.w.profile_hash)
        act=compile_capture(self.w.k,board=self.w.board,owner=self.w.owner,plan_value=p,request_fingerprint=fingerprint(self.w.k,p))
        validate_act_schema(act)
        self.assertEqual(act.roles['m']['value'],p['digest'])
        new = self.w.pin['stream_revision'].startswith('f43a4b4')
        verdict=self.w._fold()[0].apply(act)
        self.assertEqual((verdict.accepted, verdict.code), (True, None) if new else (False, 710))
        result=self.q.capture(caller='local',request_key='x',source='test',original=b'private')
        self.assertEqual((result['status'],result['verdict']['code']), ('accepted_record_only',None) if new else ('refused',710))
        self.assertEqual(len(self.q.list(caller='local')['records']),1 if new else 0)

    def test_bucket_census_refuses_unknown_even_if_kernel_would_ignore(self):
        p=plan(actor=self.w.stream_principal,ingress_caller='local',source='test',request_key='x',form='question',body=b'x',board=self.w.board,profile_hash=self.w.profile_hash,sensitivity='public',rights='self')
        act=compile_capture(self.w.k,board=self.w.board,owner=self.w.owner,plan_value=p,request_fingerprint=fingerprint(self.w.k,p))
        self.assertEqual(set(act.data),{'kernel_checked','bridge_envelope','provenance_policy'})
        act.data['kernel_checked']['grant_override']=True
        with self.assertRaises(ValueError): validate_act_schema(act)
        with self.assertRaises(ValueError): flatten_data({'profile':{}})

    def test_frame_expansion_preserves_direct_capture_act_identity(self):
        left=ReferenceWriter(self.tmp.name+'/left',KERNEL,board='synthetic-shared')
        right=ReferenceWriter(self.tmp.name+'/right',KERNEL,board='synthetic-shared')
        kw=dict(caller='local',request_key='same',source='test',original=b'Why?',sensitivity='public',rights='self')
        direct=Questions(left).capture(**kw)
        frame=Questions(right).capture_frame(**kw,facets=[{'kind':'topic','value':'stream','assertor':'lab-principal'}])
        self.assertEqual(direct['record'],frame['capture']['record'])
        self.assertEqual(frame['facets'][0]['proposal']['citation'],direct['record'])
        self.assertIsNone(frame['facets'][0]['proposal']['coordinate'])
        self.assertEqual(len(right.log.read()),2)  # genesis and capture only; no fabricated facet act

    def test_invalid_or_unresolvable_frame_fails_before_capture(self):
        kw=dict(caller='local',request_key='x',source='test',original=b'Why?',sensitivity='public',rights='self')
        with self.assertRaises(ValueError): self.q.capture_frame(**kw,facets='corrupt')
        with self.assertRaises(ValueError):
            self.q.capture_frame(**kw,facets=[{'kind':'sensitivity','value':'private','assertor':'lab-principal'}])
        with mock.patch('assemble.services._load_vocabulary',side_effect=ValueError('stale declaration')):
            with self.assertRaises(ValueError): self.q.capture_frame(**kw,facets=[])
        self.assertEqual(self.q.list(caller='local')['records'],[])

    def test_partial_frame_retagging_preserves_capture_identity(self):
        f=[{'kind':'topic','value':'stream','assertor':'lab-principal'}, {'kind':'grant','value':'owner','assertor':'lab-principal'}]
        kw=dict(caller='local',request_key='x',source='test',original=b'Why?',sensitivity='public',rights='self')
        first=self.q.capture_frame(**kw,facets=f)
        second=self.q.capture_frame(**kw,facets=[])
        self.assertEqual(first['status'],'partial')
        self.assertEqual([x['status'] for x in first['facets']],['unmapped','refused'])
        self.assertEqual(first['capture']['record'],second['capture']['record'])
        self.assertEqual(len(self.q.list(caller='local')['records']),1)
        with self.assertRaises(ValueError): self.q.capture_frame(**kw,facets=[],atomic=True)

    def test_ingress_is_digest_bound_and_never_authority(self):
        ingress=Ingress('claimant:a','recorder:b','operator:researcher','sector:lab',self.w.board)
        kw=dict(caller='local',request_key='x',source='source:c',original=b'Why?',sensitivity='public',rights='self')
        result=self.q.capture(**kw,ingress=ingress)
        self.assertEqual(result['status'],'accepted_record_only')
        act=self.w._decode_act(__import__('assemble.journal',fromlist=['decoded_act']).decoded_act(self.w.log.read()[-1]['act_base64']))
        value=act.data['provenance_policy']['ingress']
        self.assertEqual(value['claimant'],'claimant:a')
        self.assertEqual(value['recorder'],'recorder:b')
        self.assertIsNone(value['authenticated_principal'])
        self.assertEqual(value['authority'],'none')
        changed=Ingress('claimant:other','recorder:b','operator:researcher','sector:lab',self.w.board)
        self.assertEqual(self.q.capture(**kw,ingress=changed)['status'],'request_conflict')
        with self.assertRaises(ValueError):
            self.q.capture(**{**kw,'request_key':'y'},ingress=Ingress('a','b','c','d','other-board'))

    def test_permanent_tagged_digest_refusal_is_recovered_from_durable_receipt(self):
        kwargs=dict(caller='local',request_key='p',source='test',original=b'private')
        first=self.q.capture(**kwargs)
        new=self.w.pin['stream_revision'].startswith('f43a4b4')
        self.assertEqual((first['status'],first['verdict']['code']),('accepted_record_only',None) if new else ('refused',710))
        replay=Questions(ReferenceWriter(self.tmp.name+'/cache',KERNEL)).capture(**kwargs)
        self.assertTrue(replay['replayed_receipt'])
        self.assertEqual(replay['verdict'],first['verdict'])
        self.assertEqual(len(self.w.orphan_candidates(caller='local')),0 if new else 1)

    def test_transient_refusal_same_key_is_sticky_new_key_rejudges(self):
        k=self.w.k; original=k.Kernel._interval_citation_checks
        def fail(kernel,act,board):
            if act.kind=='act': return k.Verdict.refuse(705,'injected transient condition')
            return original(kernel,act,board)
        kwargs=dict(caller='local',source='test',original=b'Why?',sensitivity='public',rights='self')
        with mock.patch.object(k.Kernel,'_interval_citation_checks',fail):
            first=self.q.capture(request_key='a',**kwargs)
        self.assertEqual(first['status'],'refused')
        retry=self.q.capture(request_key='a',**kwargs)
        self.assertTrue(retry['replayed_receipt'])
        self.assertEqual(retry['status'],'refused')
        self.assertEqual(self.q.capture(request_key='b',**kwargs)['status'],'accepted_record_only')

    def test_cli_rejects_duplicate_json_members_before_capture(self):
        run=subprocess.run([sys.executable,'-m','assemble','--db',self.tmp.name+'/cli','--kernel',KERNEL,
                            'questions','capture_frame'],input='{"caller":"local","caller":"attacker"}',
                           text=True,capture_output=True)
        self.assertNotEqual(run.returncode,0)
        self.assertIn('duplicate JSON key',run.stdout)
        self.assertFalse(Path(self.tmp.name+'/cli.records').exists())

    def test_refused_capture_does_not_attempt_facets(self):
        k=self.w.k; original=k.Kernel._interval_citation_checks
        def refuse(kernel,act,board):
            if act.kind=='act': return k.Verdict.refuse(603,'injected phase refusal')
            return original(kernel,act,board)
        with mock.patch.object(k.Kernel,'_interval_citation_checks',refuse):
            result=self.q.capture_frame(caller='local',request_key='x',source='test',original=b'private',facets=[{'kind':'topic','value':'stream','assertor':'lab-principal'}])
        self.assertEqual(result['capture']['status'],'refused')
        self.assertEqual(result['facets'][0]['status'],'not_attempted')
        self.assertEqual(self.q.list(caller='local')['records'],[])
