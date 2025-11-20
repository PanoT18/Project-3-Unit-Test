"""
Unit Tests
Pano T.
"""

import unittest
from datetime import datetime


def confirm_symbol(symbol):
    if not symbol:
        return False
    if symbol != symbol.upper():
        return False
    if not symbol.isalpha():
        return False
    if len(symbol) < 1 or len(symbol) > 7:
        return False
    return True


def confirm_chart_type(chart_type):
    if not chart_type:
        return False
    if len(chart_type) != 1:
        return False
    if chart_type in ["1", "2"]:
        return True
    return False


def confirm_time_series(time_series):
    if not time_series:
        return False
    if len(time_series) != 1:
        return False
    if time_series in ["1", "2", "3", "4"]:
        return True
    return False


def confirm_date(date_string):
    if not date_string:
        return False
    try:
        datetime.strptime(date_string, '%Y-%m-%d')
        return True
    except:
        return False


def confirm_date_range(start_date, end_date):
    if not confirm_date(start_date) or not confirm_date(end_date):
        return False
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')
    return end >= start


class TestStockSymbol(unittest.TestCase):
    
    def test_valid_symbol(self):
        self.assertTrue(confirm_symbol('AAPL'))
    
    def test_invalid_symbol(self):
        self.assertFalse(confirm_symbol('aapl'))
        self.assertFalse(confirm_symbol('AAP1'))
        self.assertFalse(confirm_symbol('ABCDEFGH'))


class TestChartType(unittest.TestCase):
    
    def test_valid_chart_type(self):
        self.assertTrue(confirm_chart_type('1'))
        self.assertTrue(confirm_chart_type('2'))
    
    def test_invalid_chart_type(self):
        self.assertFalse(confirm_chart_type('3'))


class TestTimeSeries(unittest.TestCase):
    
    def test_valid_time_series(self):
        self.assertTrue(confirm_time_series('1'))
        self.assertTrue(confirm_time_series('4'))
    
    def test_invalid_time_series(self):
        self.assertFalse(confirm_time_series('5'))


class TestStartDate(unittest.TestCase):
    
    def test_valid_start_date(self):
        self.assertTrue(confirm_date('2024-01-15'))
    
    def test_invalid_start_date(self):
        self.assertFalse(confirm_date('2024/01/15'))
        self.assertFalse(confirm_date('01-15-2024'))


class TestEndDate(unittest.TestCase):
    
    def test_valid_end_date(self):
        self.assertTrue(confirm_date('2024-12-31'))
    
    def test_invalid_end_date(self):
        self.assertFalse(confirm_date('2024/12/31'))


class TestDateRange(unittest.TestCase):
    
    def test_valid_date_range(self):
        self.assertTrue(confirm_date_range('2024-01-01', '2024-12-31'))
    
    def test_invalid_date_range(self):
        self.assertFalse(confirm_date_range('2024-12-31', '2024-01-01'))


if __name__ == '__main__':
    unittest.main()