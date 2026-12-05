import unittest

from service import run


class Part1Checks(unittest.TestCase):
    def test_repeated_readings_accumulate(self):
        request = {'usage': [{'id': 'a', 'tenant': 't', 'at': 0, 'units': 3},
                   {'id': 'b', 'tenant': 't', 'at': 1, 'units': 4}],
         'rates': [{'upTo': None, 'cents': 2}]}
        expected = {'invoices': {'t': {'units': 7, 'cents': 14}}}
        self.assertEqual(expected, run(request))

    def test_a_reported_zero_is_still_present(self):
        request = {'usage': [{'id': 'a', 'tenant': 't', 'at': 0, 'units': 0}],
         'rates': [{'upTo': None, 'cents': 2}]}
        expected = {'invoices': {'t': {'units': 0, 'cents': 0}}}
        self.assertEqual(expected, run(request))
