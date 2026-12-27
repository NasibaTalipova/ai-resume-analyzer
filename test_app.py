import unittest
from fastapi.testclient import TestClient
from app import app,compare
class Tests(unittest.TestCase):
    def test_coverage(self): self.assertEqual(compare("Python SQL","Python SQL Docker")["coverage_pct"],66.7)
    def test_boundary(self): self.assertEqual(compare("JavaScript","Java")["matched"],[])
    def test_unknown(self): self.assertIsNone(compare("foo","bar")["coverage_pct"])
    def test_api(self):
        c=TestClient(app); self.assertEqual(c.post("/analyze",json={"resume":"Python","job":"Python"}).json()["coverage_pct"],100); self.assertEqual(c.post("/analyze",json={"resume":"","job":"x"}).status_code,422)
if __name__=="__main__": unittest.main()
