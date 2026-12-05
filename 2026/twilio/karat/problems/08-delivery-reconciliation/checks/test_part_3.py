import unittest

from service import run


class Part3Checks(unittest.TestCase):
    def test_conflict_is_reported_once(self):
        request = {'audit': True,
         'events': [{'id': 'a',
                     'message': 'm',
                     'tenant': 't',
                     'version': 2,
                     'status': 'sent'},
                    {'id': 'b',
                     'message': 'm',
                     'tenant': 't',
                     'version': 2,
                     'status': 'failed'},
                    {'id': 'b',
                     'message': 'm',
                     'tenant': 't',
                     'version': 2,
                     'status': 'failed'},
                    {'id': 'c',
                     'message': 'm',
                     'tenant': 't',
                     'version': 1,
                     'status': 'failed'},
                    {'id': 'd',
                     'message': 'm',
                     'tenant': 't',
                     'version': 3,
                     'status': 'delivered'}]}
        expected = {'messages': {'m': 'delivered'},
         'counts': {'t': {'delivered': 1}},
         'conflicts': ['b']}
        self.assertEqual(expected, run(request))

    def test_empty_audit_includes_empty_conflicts(self):
        request = {'audit': True, 'events': []}
        expected = {'messages': {}, 'counts': {}, 'conflicts': []}
        self.assertEqual(expected, run(request))
