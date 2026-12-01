import unittest

import normalize


class TidyTest(unittest.TestCase):
    def test_removes_tashkeel(self):
        self.assertEqual(normalize.tidy("العَرَبِيَّة"), "العربية")

    def test_unifies_alef(self):
        self.assertEqual(normalize.tidy("أحمد إبراهيم آمال"), "احمد ابراهيم امال")

    def test_unifies_ya(self):
        self.assertEqual(normalize.tidy("مصطفى"), "مصطفي")

    def test_ta_marbuta_is_optional(self):
        self.assertEqual(normalize.tidy("مدرسة", ta_marbuta=True), "مدرسه")
        self.assertEqual(normalize.tidy("مدرسة"), "مدرسة")

    def test_collapses_whitespace(self):
        self.assertEqual(normalize.tidy("  سطر   واحد \n\n  سطر  ثاني "), "سطر واحد\nسطر ثاني")


if __name__ == "__main__":
    unittest.main()
