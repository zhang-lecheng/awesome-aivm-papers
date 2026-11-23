"""Exercise publication boundaries and reproducible generation without network access."""
import argparse
import contextlib
import copy
import io
import json
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import radar
import build

class PipelineTests(unittest.TestCase):
    def sample(self):
        candidate={'id':'arxiv:2610.12345','arxiv_id':'2610.12345','version':'2610.12345v1','title':'A metabolic model','date':'2026-10-22','year':2026,'url':'https://arxiv.org/abs/2610.12345','venue':'arXiv','source':'arXiv','authors':'A. Researcher'}
        manifest={'date':'2026-10-23','since':'2026-10-09','until':'2026-10-23','sources':[{'source':'test','ok':True,'returned':1,'total_hits':1}],'candidates':[candidate],'candidate_count':1}
        p={'id':candidate['id'],'category':'hybrid','status':'watch','summary_zh':'论文把代谢网络与学习方法结合，并讨论预测代谢通量的验证方法。','why_read':'了解学习模型需要哪些输入与真实标签。','limitation':'目前只核对摘要，尚未核对全文的独立验证。','new_question':'从网络约束出发，哪些代谢响应可以预测？','scores':dict(question=20,decision=10,information=10,evaluation=10,evidence=5,nontriviality=3),'innovation_score':58,'evidence_level':'abstract','evidence_urls':[candidate['url']]}
        p.update(summary_en='The paper combines metabolic networks and learning to examine flux prediction and validation.',
                 why_read_en='Understand the inputs and measured targets required for a learning model.',
                 limitation_en='Only the abstract was checked; independent validation in the full text remains unverified.')
        decision={'date':manifest['date'],'editorial_zh':'本周候选讨论代谢模型的预测与验证，只有摘要的工作暂列观察区。',
                  'editorial_en':'This week covers metabolic prediction and validation; abstract-only work remains on the watchlist.','papers':[p]}
        return manifest,decision

    def test_canonical_arxiv_removes_version(self):
        self.assertEqual(radar.identity({'arxiv_id':'2610.12345v3'}),'arxiv:2610.12345')

    def test_metadata_does_not_come_from_model(self):
        m,d=self.sample();d['papers'][0]['title']='fabricated title'
        self.assertEqual(radar.validate(d,m)[0]['title'],'A metabolic model')

    def test_abstract_cannot_enter_featured(self):
        m,d=self.sample();d['papers'][0]['status']='featured'
        with self.assertRaises(ValueError):radar.validate(d,m)

    def test_bad_score_and_unknown_candidate_rejected(self):
        m,d=self.sample();d['papers'][0]['innovation_score']=99
        with self.assertRaises(ValueError):radar.validate(d,m)
        m,d=self.sample();d['papers'][0]['id']='arxiv:0000.00000'
        with self.assertRaises(ValueError):radar.validate(d,m)

    def test_english_annotations_required_for_weekly_entries(self):
        for key in ('summary_en','why_read_en','limitation_en'):
            m,d=self.sample();del d['papers'][0][key]
            with self.subTest(field=key),self.assertRaises(ValueError):
                radar.validate(d,m)
        m,d=self.sample();del d['editorial_en']
        with self.assertRaises(ValueError):radar.validate(d,m)

    def test_rerun_is_idempotent_and_failure_does_not_advance(self):
        m,d=self.sample()
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);runtime=root/'.runtime';runtime.mkdir();(root/'data').mkdir();(root/'docs').mkdir()
            radar.write(root/'data/papers.json',[]);radar.write(runtime/'input.json',m);radar.write(runtime/'decision.json',d)
            a=argparse.Namespace(candidates=str(runtime/'input.json'),decisions=str(runtime/'decision.json'),dry_run=False,publish=True)
            with patch.object(radar,'ROOT',root),patch.object(radar,'RUNTIME',runtime),patch.object(build,'ROOT',root),contextlib.redirect_stdout(io.StringIO()):
                with patch.object(radar,'publish_repo',side_effect=RuntimeError('push failed')):
                    with self.assertRaises(RuntimeError):radar.apply(a)
                self.assertFalse((runtime/'state.json').exists())
                with patch.object(radar,'publish_repo',return_value='test-commit'):
                    radar.apply(a)
                    first=(root/'docs/data.json').read_bytes()
                    radar.apply(a)
                self.assertEqual(first,(root/'docs/data.json').read_bytes())
                self.assertEqual(len(radar.read(root/'data/papers.json')),1)
                self.assertEqual(radar.read(runtime/'state.json')['last_successful_run'],'2026-10-23')
                english=(root/'README.md').read_text()
                chinese=(root/'README.zh-CN.md').read_text()
                self.assertIn('[简体中文](README.zh-CN.md)',english)
                self.assertIn('[English](README.md)',chinese)
                self.assertIn('The paper combines metabolic networks',english)
                self.assertIn('论文把代谢网络与学习方法结合',chinese)

    def test_empty_week_keeps_existing_library(self):
        m,d=self.sample();d['papers']=[]
        self.assertEqual(radar.validate(d,m),[])

class ArxivCollectionTests(unittest.TestCase):
    XML=b'''<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <entry>
    <id>http://arxiv.org/abs/2611.21775v1</id>
    <published>2026-11-16T12:00:00Z</published>
    <updated>2026-11-18T12:00:00Z</updated>
    <title>Rule-based curation of a genome-scale model</title>
    <summary>Abstract text.</summary>
    <author><name>A. Author</name></author>
  </entry>
</feed>'''

    def http_error(self,code):
        return urllib.error.HTTPError('https://export.arxiv.org/api/query',code,'Error',{},None)

    def raising(self,code):
        def boom(*args,**kwargs):
            raise self.http_error(code)
        return boom

    def test_arxiv_retries_and_alternates_routes(self):
        responses=[self.http_error(429),TimeoutError('read timed out'),self.XML]
        with patch.object(radar,'http_get',side_effect=responses) as fetch,\
             patch.object(radar.time,'sleep') as sleep:
            records,total=radar.arxiv('2026-11-12','2026-11-22')
        self.assertEqual(total,1)
        self.assertEqual(records[0]['id'],'arxiv:2611.21775')
        self.assertEqual(records[0]['title'],'Rule-based curation of a genome-scale model')
        routes=[c.kwargs['direct'] for c in fetch.call_args_list]
        self.assertEqual(routes,[True,False,True])
        self.assertEqual(sleep.call_count,2)

    def test_arxiv_failure_reports_every_attempt(self):
        with patch.object(radar,'http_get',side_effect=self.raising(429)),\
             patch.object(radar.time,'sleep'):
            with self.assertRaises(RuntimeError) as ctx:
                radar.arxiv('2026-11-12','2026-11-22')
        message=str(ctx.exception)
        self.assertIn(f'{len(radar.ARXIV_ROUTES)} 次尝试失败',message)
        self.assertEqual(message.count('429'),len(radar.ARXIV_ROUTES))

    def test_arxiv_bad_query_is_not_retried(self):
        with patch.object(radar,'http_get',side_effect=self.raising(400)) as fetch,\
             patch.object(radar.time,'sleep'):
            with self.assertRaises(RuntimeError):radar.arxiv('2026-11-12','2026-11-22')
        self.assertEqual(fetch.call_count,1)

    def test_openalex_abstract_is_rebuilt_in_position_order(self):
        inverted={'Metabolic':[0],'flux':[1],'is':[2],'predicted':[3],'here.':[4]}
        self.assertEqual(radar._openalex_abstract(inverted),'Metabolic flux is predicted here.')

    def test_openalex_fallback_maps_doi_to_arxiv_identity(self):
        payload={'meta':{'count':1},'results':[{
            'doi':'https://doi.org/10.48550/arxiv.2611.21775','title':'Rule-based curation',
            'publication_date':'2026-11-16','updated_date':'2026-11-22T12:00:00','type':'preprint',
            'authorships':[{'author':{'display_name':'Jaewook Lee'}}],
            'abstract_inverted_index':{'Model':[0],'curation':[1],'works.':[2]}}]}
        with patch.object(radar,'http_get',return_value=json.dumps(payload).encode()):
            records,total=radar.openalex_arxiv('2026-11-12','2026-11-22')
        self.assertEqual(total,1)
        self.assertEqual(records[0]['id'],'arxiv:2611.21775')
        self.assertEqual(records[0]['abstract'],'Model curation works.')
        self.assertNotIn('version',records[0])
        self.assertEqual(records[0]['url'],'https://arxiv.org/abs/2611.21775')

    def test_collect_uses_openalex_fallback_when_arxiv_fails(self):
        record={'id':'arxiv:2611.21775','arxiv_id':'2611.21775','title':'Rule-based curation','abstract':'x',
                'date':'2026-11-16','updated':'2026-11-16','year':2026,'venue':'arXiv',
                'url':'https://arxiv.org/abs/2611.21775','source':'arXiv · OpenAlex 回退','kind':'preprint','authors':'A. Author'}
        args=argparse.Namespace(since='2026-11-19',date='2026-11-23')
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);runtime=root/'.runtime';runtime.mkdir();(root/'data').mkdir()
            with patch.object(radar,'ROOT',root),patch.object(radar,'RUNTIME',runtime),\
                 patch.object(radar,'epmc',return_value=([],0)),\
                 patch.object(radar,'arxiv',side_effect=RuntimeError('arXiv API 连续 5 次尝试失败（direct HTTP 429）')),\
                 patch.object(radar,'openalex_arxiv',return_value=([record],1)),\
                 contextlib.redirect_stdout(io.StringIO()):
                radar.collect(args)
            manifest=json.loads((runtime/'candidates-2026-11-23.json').read_text())
        by_name={s['source']:s for s in manifest['sources']}
        self.assertFalse(by_name['arXiv']['ok'])
        self.assertIn('5 次尝试失败',by_name['arXiv']['error'])
        self.assertTrue(by_name['arXiv · OpenAlex 回退']['ok'])
        self.assertIn('OpenAlex',by_name['arXiv · OpenAlex 回退']['note'])
        self.assertEqual([c['id'] for c in manifest['candidates']],['arxiv:2611.21775'])

if __name__=='__main__':unittest.main()
