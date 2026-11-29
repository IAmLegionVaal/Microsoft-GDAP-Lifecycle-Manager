import importlib.util
import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from normalize_export import normalize
class AdapterTests(unittest.TestCase):
    def test_removes_identity(self):
        result=normalize({'value':[{'status':'active','endDateTime':'2030-01-20T00:00:00Z','customer':{'displayName':'PRIVATE SENTINEL'},'autoExtendDuration':'PT0S'}]})
        self.assertNotIn('PRIVATE SENTINEL',str(result))
        self.assertIsNone(result['records'][0]['privileged_roles'])
    def test_incomplete_rejected(self):
        with self.assertRaises(ValueError):
            normalize({'value':[],'@odata.nextLink':'not-fetched'})
    def test_unrecognized_status_rejected(self):
        with self.assertRaises(ValueError):
            normalize({'value':[{'status':'new-unknown-state'}]})
