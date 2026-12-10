import importlib.util
import unittest
from unittest.mock import patch
from pathlib import Path
spec=importlib.util.spec_from_file_location('plan',Path(__file__).with_name('plan.py'))
plan=importlib.util.module_from_spec(spec);spec.loader.exec_module(plan)

class PlanTests(unittest.TestCase):
    def test_document_paths(self):
        for path in ['docs/RELEASING.md','docs/journal/a.txt','frontier/tools/a.py','README.md','nested/a.md']:
            self.assertFalse(plan.site_path(path),path)
        for path in ['build.py','data/families/x.toml','assets/app.js','.github/workflows/check.yml']:
            self.assertTrue(plan.site_path(path),path)

    def test_exact_success_and_fail_closed(self):
        run=dict(id=1,name='verify',head_sha='a'*40,app={'slug':'github-actions'},status='completed',conclusion='success')
        def check(runs,count=None):
            with patch.object(plan,'api',return_value={'check_runs':runs,'total_count':len(runs) if count is None else count}):
                return plan.successful('owner/repo','a'*40,['verify'])
        self.assertTrue(check([run]))
        self.assertFalse(check([]))
        self.assertFalse(check([run],2))
        for field,value in [('head_sha','b'*40),('conclusion','skipped'),('status','in_progress'),('app',{'slug':'other'})]:
            self.assertFalse(check([{**run,field:value}]),field)
        self.assertFalse(check([run,{**run,'id':2,'status':'queued','conclusion':None}]))

    def test_pagination(self):
        with patch.object(plan,'api',side_effect=[[{}]*100,[{'filename':'build.py'}]]):
            self.assertEqual(len(plan.pages('files')),101)

if __name__=='__main__':unittest.main()
