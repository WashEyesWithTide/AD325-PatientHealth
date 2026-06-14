import unittest
from health_record import isHealthRecordSymmetric, build_list

class TestIsHealthRecordSymmetric(unittest.TestCase):
 
    def test_odd_length_palindrome(self):
        head = build_list([80, 90, 100, 90, 80])
        self.assertTrue(isHealthRecordSymmetric(head))
 
    def test_even_length_palindrome(self):
        head = build_list([70, 85, 85, 70])
        self.assertTrue(isHealthRecordSymmetric(head))
 
    def test_non_palindrome(self):
        head = build_list([60, 75, 90, 80])
        self.assertFalse(isHealthRecordSymmetric(head))
 
    def test_empty_list(self):
        self.assertTrue(isHealthRecordSymmetric(None))
 
    def test_single_node(self):
        head = build_list([120])
        self.assertTrue(isHealthRecordSymmetric(head))
 
    def test_two_nodes_non_palindrome(self):
        head = build_list([100, 200])
        self.assertFalse(isHealthRecordSymmetric(head))
 
    def test_two_nodes_palindrome(self):
        head = build_list([98, 98])
        self.assertTrue(isHealthRecordSymmetric(head))
