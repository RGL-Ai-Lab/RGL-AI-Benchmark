import unittest,json
from preflight import preflight,LIMIT
SCHEMA={"type":"object","properties":{"count":{"type":"integer","minimum":0}},"required":["count"],"additionalProperties":False}
def body(content='{"count":3}',model="demo",finish="stop"):
    return json.dumps({"model":model,"choices":[{"finish_reason":finish,"message":{"content":content}}]}).encode()
class TestQuality(unittest.TestCase):
    def check_reject(self,b,schema=SCHEMA):
        r=preflight(b,"demo",schema)
        self.assertEqual(r["status"],"REJECT_OR_REVISE")
        self.assertFalse(r["auto_accept"])
    def test_valid(self):
        r=preflight(body(),"demo",SCHEMA)
        self.assertEqual(r["status"],"REVIEW_REQUIRED")
        self.assertFalse(r["auto_accept"])
    def test_wrong_model(self): self.check_reject(body(model="other"))
    def test_truncated(self): self.check_reject(body(finish="length"))
    def test_duplicate(self): self.check_reject(body('{"count":1,"count":2}'))
    def test_nan(self): self.check_reject(body('{"count":NaN}'))
    def test_schema(self): self.check_reject(body('{"count":-1}'))
    def test_boolean(self): self.check_reject(body('{"count":true}'))
    def test_extra(self): self.check_reject(body('{"count":1,"extra":2}'))
    def test_oversize(self): self.check_reject(b"x"*(LIMIT+1))
    def test_invalid_envelope(self): self.check_reject(b"[]")
    def test_remote_ref(self): self.check_reject(body(),{"$ref":"https://example.invalid/schema"})
    def test_invalid_schema(self): self.check_reject(body(),{"type":"invalid"})
if __name__=="__main__": unittest.main()
