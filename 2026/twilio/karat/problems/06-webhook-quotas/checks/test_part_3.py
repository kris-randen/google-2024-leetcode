import unittest

from service import run


class Part3Checks(unittest.TestCase):
    def test_retry_waits_until_both_scopes_fit(self):
        request = {'window': 10,
         'tenantLimit': 5,
         'routeLimits': {'a': 3},
         'explainRetry': True,
         'requests': [{'tenant': 't', 'route': 'a', 'at': 0, 'weight': 2},
                      {'tenant': 't', 'route': 'b', 'at': 2, 'weight': 3},
                      {'tenant': 't', 'route': 'a', 'at': 3, 'weight': 3}]}
        expected = {'decisions': [{'allowed': True, 'retryAt': None},
                       {'allowed': True, 'retryAt': None},
                       {'allowed': False, 'retryAt': 12}]}
        self.assertEqual(expected, run(request))

    def test_oversized_request_has_no_retry_time(self):
        request = {'window': 10,
         'tenantLimit': 2,
         'explainRetry': True,
         'requests': [{'tenant': 't', 'route': 'a', 'at': 0, 'weight': 3}]}
        expected = {'decisions': [{'allowed': False, 'retryAt': None}]}
        self.assertEqual(expected, run(request))
