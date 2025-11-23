import unittest
from input_validation import (
    is_valid_symbol,
    is_valid_chart_type,
    is_valid_time_series,
    is_valid_date
)


class TestInputValidation(unittest.TestCase):

    def test_symbol_valid_basic(self):
        self.assertTrue(is_valid_symbol("AAPL"))
        self.assertTrue(is_valid_symbol("T"))
        self.assertTrue(is_valid_symbol("GOOG"))

    def test_symbol_valid_max_length(self):
        self.assertTrue(is_valid_symbol("ABCDEFG"))

    def test_symbol_too_long(self):
        self.assertFalse(is_valid_symbol("ABCDEFGH"))

    def test_symbol_not_uppercase(self):
        self.assertFalse(is_valid_symbol("aapl"))
        self.assertFalse(is_valid_symbol("AaPL"))

    def test_symbol_with_numbers_or_symbols(self):
        self.assertFalse(is_valid_symbol("AAPL1"))
        self.assertFalse(is_valid_symbol("APPL!"))
        self.assertFalse(is_valid_symbol("1234"))

    def test_symbol_empty(self):
        self.assertFalse(is_valid_symbol(""))

    def test_chart_type_valid(self):
        self.assertTrue(is_valid_chart_type("1"))
        self.assertTrue(is_valid_chart_type("2"))

    def test_chart_type_invalid_number(self):
        self.assertFalse(is_valid_chart_type("0"))
        self.assertFalse(is_valid_chart_type("3"))
        self.assertFalse(is_valid_chart_type("9"))

    def test_chart_type_invalid_format(self):
        self.assertFalse(is_valid_chart_type("a"))
        self.assertFalse(is_valid_chart_type("12"))
        self.assertFalse(is_valid_chart_type(""))

    def test_time_series_valid(self):
        self.assertTrue(is_valid_time_series("1"))
        self.assertTrue(is_valid_time_series("2"))
        self.assertTrue(is_valid_time_series("3"))
        self.assertTrue(is_valid_time_series("4"))

    def test_time_series_invalid_number(self):
        self.assertFalse(is_valid_time_series("0"))
        self.assertFalse(is_valid_time_series("5"))
        self.assertFalse(is_valid_time_series("9"))

    def test_time_series_invalid_format(self):
        self.assertFalse(is_valid_time_series("a"))
        self.assertFalse(is_valid_time_series("12"))
        self.assertFalse(is_valid_time_series(""))

    def test_date_valid(self):
        self.assertTrue(is_valid_date("2024-11-22"))
        self.assertTrue(is_valid_date("2000-01-01"))
        self.assertTrue(is_valid_date("1999-12-31"))

    def test_date_wrong_format(self):
        self.assertFalse(is_valid_date("11-22-2024"))
        self.assertFalse(is_valid_date("2024/11/22"))
        self.assertFalse(is_valid_date("20241122"))
        self.assertFalse(is_valid_date("2024-1-1"))

    def test_date_impossible_date(self):
        self.assertFalse(is_valid_date("2024-13-01"))
        self.assertFalse(is_valid_date("2024-02-30"))
        self.assertFalse(is_valid_date("2023-00-10"))

    def test_date_empty_or_not_string(self):
        self.assertFalse(is_valid_date(""))
        self.assertFalse(is_valid_date(None))
        self.assertFalse(is_valid_date(1234))


if __name__ == "__main__":
    unittest.main()
