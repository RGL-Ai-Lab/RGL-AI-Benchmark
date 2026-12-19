import unittest
from benchmark import evaluate,score
R={"requested_model":"demo","actual_model":"demo","case":"multiply","seconds":1.2,"answer":"391","completed":True}
class Tests(unittest.TestCase):
 def test_numeric(self):self.assertTrue(evaluate("391.0","391"))
 def test_text(self):self.assertFalse(evaluate("Result: 391","391"))
 def test_json(self):self.assertTrue(evaluate('{"result":42}',"json42"))
 def test_duplicate_json(self):self.assertFalse(evaluate('{"result":42,"result":42}',"json42"))
 def test_bool(self):self.assertFalse(evaluate('{"result":true}',"json42"))
 def test_identity(self):self.assertEqual(score([{**R,"actual_model":"wrong"}])["demo"]["passed"],0)
 def test_incomplete(self):self.assertFalse(score([R])["demo"]["complete_suite"])
 def test_duplicate(self):
  with self.assertRaises(ValueError):score([R,R])
