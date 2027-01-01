import unittest

from tidycsv import find_bad_rows


class FindBadRowsTest(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(list(find_bad_rows(["a,b", "1,2"])), [])

    def test_short_and_long(self):
        self.assertEqual(list(find_bad_rows(["a,b", "1", "1,2,3"])),
                         [(2, 2, 1), (3, 2, 3)])

    def test_quoted_comma_and_blank_line(self):
        self.assertEqual(list(find_bad_rows(["a,b", "", '"x,y",2'])), [])


if __name__ == "__main__":
    unittest.main()
