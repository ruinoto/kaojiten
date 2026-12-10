"""Advisory failures must not hide a required-check failure or a foreign status."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'frontier/tools'))
import unittest
from continuation import summarise_checks

class GateTests(unittest.TestCase):
    def test_advisory_does_not_block(self):
        required=dict(id=1,name='verify',app={'slug':'github-actions'},status='completed',conclusion='success')
        advisory={**required,'id':2,'name':'advisory-browser','status':'in_progress','conclusion':None}
        status={'state':'pending','statuses':[]}
        self.assertEqual(summarise_checks([required,advisory],status)[0],'success')
        advisory['status']='completed';advisory['conclusion']='failure'
        self.assertEqual(summarise_checks([required,advisory],status)[0],'success')
        required['conclusion']='failure'
        self.assertEqual(summarise_checks([required,advisory],status)[0],'failure')
        required['conclusion']='success';advisory['app']={'slug':'untrusted'}
        self.assertEqual(summarise_checks([required,advisory],status)[0],'failure')
        self.assertEqual(summarise_checks([],status)[0],'pending')

if __name__=='__main__':unittest.main()
