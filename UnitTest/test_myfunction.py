# 测试文件一般带有test_前缀

import unittest
from UnitTest.myfunction import add,subtract,multiply,divide

class TestMyFunction(unittest.TestCase):
    def setUp(self):
        print("\n Call setUp ")

    def tearDown(self):
        print("\n Call tearDown ")
        
    def test_add(self):
        print(" test_add  ")
        self.assertEqual(add(1,2),3)
        self.assertEqual(add(2,3),5)
        self.assertEqual(add(4,1),5)
    def test_subtract(self):
        print(" test_subtract  ")
        self.assertEqual(subtract(2,1),1)
        self.assertEqual(subtract(3,1),2)

    def test_multiply(self):
        print(" test_multiply  ")
        self.assertEqual(multiply(1,2),2)
        self.assertEqual(multiply(2,2),4)

    def test_divide(self):
        print(" test_divide  ")
        self.assertEqual(divide(4,2),2)
        with self.assertRaises(ZeroDivisionError):
            divide(4,0)

if __name__ == '__main__':
    unittest.main()