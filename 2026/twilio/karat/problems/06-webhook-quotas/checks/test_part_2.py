import unittest

from service import run


class Part2Checks(unittest.TestCase):
    def test_route_denial_must_not_charge_tenant_capacity(self):
        request = {'window': 10,
         'tenantLimit': 5,
         'routeLimits': {'a': 2},
         'requests': [{'tenant': 't', 'route': 'a', 'at': 0, 'weight': 2},
                      {'tenant': 't', 'route': 'a', 'at': 1, 'weight': 2},
                      {'tenant': 't', 'route': 'b', 'at': 1, 'weight': 3},
                      {'tenant': 'u', 'route': 'a', 'at': 1, 'weight': 2}]}
        expected = {'decisions': [True, False, True, True]}
        self.assertEqual(expected, run(request))

    def test_tenant_quota_spans_routes(self):
        request = {'window': 10,
         'tenantLimit': 3,
         'requests': [{'tenant': 't', 'route': 'a', 'at': 0, 'weight': 3},
                      {'tenant': 't', 'route': 'b', 'at': 0, 'weight': 2}]}
        expected = {'decisions': [True, False]}
        self.assertEqual(expected, run(request))
