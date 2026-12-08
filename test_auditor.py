import unittest
from pathlib import Path
from auditor import audit
class AuditTests(unittest.TestCase):
    def test_good(self):
        self.assertEqual(audit('<html lang="en"><title>Example</title><h1>Hi</h1><img alt="Tree"><label for="x">Email</label><input id="x"></html>'),(100,[]))
    def test_demo(self):
        score,issues=audit(Path(__file__).with_name('sample.html').read_text(encoding='utf-8')); self.assertEqual(score,63); self.assertEqual(len(issues),5)
    def test_decorative_image(self):
        self.assertFalse(any(i['rule']=='Missing image alternative' for i in audit('<img alt="">')[1]))
    def test_aria_label(self):
        self.assertFalse(any(i['rule']=='Missing accessible name' for i in audit('<button aria-label="Close"></button>')[1]))
    def test_input_button(self):
        self.assertTrue(any(i['rule']=='Missing input button name' for i in audit('<input type="image">')[1]))
    def test_score_floor(self):
        self.assertEqual(audit('<img>'*20)[0],0)
    def test_wrapped_label(self):
        self.assertFalse(any(i['rule']=='Missing form label' for i in audit('<label>Email<input></label>')[1]))
if __name__=='__main__': unittest.main()
