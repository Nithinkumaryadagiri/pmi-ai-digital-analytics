import unittest
from main import funnel,conversion,ab_test
class T(unittest.TestCase):
 def test_funnel(self): self.assertEqual(funnel()["view"],4)
 def test_conv(self): self.assertEqual(conversion(),0.75)
 def test_ab(self): self.assertEqual(ab_test()["B"],1.0)
if __name__=="__main__": unittest.main()
