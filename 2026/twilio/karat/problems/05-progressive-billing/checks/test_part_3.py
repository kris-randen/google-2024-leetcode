import unittest

from service import run


class Part3Checks(unittest.TestCase):
    def test_a_correction_crosses_a_plan_boundary(self):
        request = {'usage': [{'id': 'a', 'tenant': 't', 'at': 2, 'units': 90},
                   {'id': 'b', 'tenant': 't', 'at': 3, 'units': 20},
                   {'id': 'a', 'tenant': 't', 'at': 10, 'units': 90}],
         'rates': [{'upTo': 100, 'cents': 2}, {'upTo': None, 'cents': 5}],
         'plans': {'t': [{'effective': 10,
                          'rates': [{'upTo': 50, 'cents': 3},
                                    {'upTo': None, 'cents': 4}]}]},
         'includeBands': True}
        expected = {'invoices': {'t': {'units': 110, 'cents': 350, 'bandUnits': [70, 40]}}}
        self.assertEqual(expected, run(request))

    def test_identical_replay_contributes_once(self):
        request = {'usage': [{'id': 'a', 'tenant': 't', 'at': 0, 'units': 2},
                   {'id': 'a', 'tenant': 't', 'at': 0, 'units': 2}],
         'rates': [{'upTo': None, 'cents': 3}]}
        expected = {'invoices': {'t': {'units': 2, 'cents': 6}}}
        self.assertEqual(expected, run(request))
