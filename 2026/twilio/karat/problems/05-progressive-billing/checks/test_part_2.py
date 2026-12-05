import unittest

from service import run


class Part2Checks(unittest.TestCase):
    def test_only_extra_usage_pays_the_higher_rate(self):
        request = {'usage': [{'id': 'a', 'tenant': 't', 'at': 0, 'units': 130}],
         'rates': [{'upTo': 100, 'cents': 2}, {'upTo': None, 'cents': 5}],
         'includeBands': True}
        expected = {'invoices': {'t': {'units': 130, 'cents': 350, 'bandUnits': [100, 30]}}}
        self.assertEqual(expected, run(request))

    def test_exactly_at_a_threshold(self):
        request = {'usage': [{'id': 'a', 'tenant': 't', 'at': 0, 'units': 100}],
         'rates': [{'upTo': 100, 'cents': 2}, {'upTo': None, 'cents': 5}],
         'includeBands': True}
        expected = {'invoices': {'t': {'units': 100, 'cents': 200, 'bandUnits': [100, 0]}}}
        self.assertEqual(expected, run(request))
