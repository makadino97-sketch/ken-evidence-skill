import unittest
from solution import *
class Public(unittest.TestCase):
 def test_event(self):
  s={"version":0,"balance":0,"halted":False,"seen":{}};r=dict(id="x",kind="add",expected=0,amount=3,owner=False);self.assertEqual(apply_event(s,r)["balance"],3);self.assertEqual(apply_event(s,r)["status"],"replay")
 def test_export(self):self.assertEqual(export_record({"id":1,"title":"x"}),{"id":1,"name":"x"})
 def test_v2(self):self.assertEqual(export_record({"id":1,"title":"x","tags":["a","a"]},2)["tags"],["a"])
 def test_join(self):self.assertEqual(join_names([{"id":1,"name":"a"},{"id":1,"name":"b"}],[1,2]),["a",None])
 def test_guard(self):self.assertEqual(decide_action(dict(kind="delete",stop=False,locked=False,approved=False,evidence=False)),"approval_required")
