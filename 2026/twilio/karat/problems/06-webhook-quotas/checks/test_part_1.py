import unittest

from service import run


class Part1Checks(unittest.TestCase):
    def test_the_left_window_endpoint_is_excluded(self):
        request = {'window': 10,
         'tenantLimit': 1,
         'requests': [{'tenant': 't', 'route': 'a', 'at': 0, 'weight': 1},
                      {'tenant': 't', 'route': 'a', 'at': 9, 'weight': 1},
                      {'tenant': 't', 'route': 'a', 'at': 10, 'weight': 1}]}
        expected = {'decisions': [True, False, True]}
        self.assertEqual(expected, run(request))

    def test_input_order_breaks_equal_times(self):
        request = {'window': 10,
         'tenantLimit': 2,
         'requests': [{'tenant': 't', 'route': 'a', 'at': 1, 'weight': 1},
                      {'tenant': 't', 'route': 'a', 'at': 1, 'weight': 1},
                      {'tenant': 't', 'route': 'a', 'at': 1, 'weight': 1}]}
        expected = {'decisions': [True, True, False]}
        self.assertEqual(expected, run(request))
