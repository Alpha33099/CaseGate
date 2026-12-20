import unittest
from casegate import report


class Check(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(report(['a/b','a/c'], []), [])

    def test_directory(self):
        self.assertEqual(report(['A/b','a/c'], [])[0]['paths'], ['A','a'])

    def test_legacy(self):
        self.assertEqual(report(['Foo','foo'], ['foo','Foo']), [])

    def test_third(self):
        self.assertEqual(report(['Foo','foo','FOO'], ['Foo','foo'])[0]['introduced'], ['FOO'])

    def test_unicode(self):
        self.assertTrue(report(['café','cafe\u0301'], []))

    def test_file_directory(self):
        self.assertTrue(report(['App','app/main'], []))

    def test_resolved(self):
        self.assertEqual(report(['Foo'], ['Foo','foo']), [])
