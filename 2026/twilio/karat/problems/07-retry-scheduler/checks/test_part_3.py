import unittest

from service import run


class Part3Checks(unittest.TestCase):
    def test_old_delayed_generation_cannot_replace_a_resubmission(self):
        request = {'operations': [{'op': 'submit', 'id': 'a', 'readyAt': 5, 'priority': 9},
                        {'op': 'cancel', 'id': 'a'},
                        {'op': 'submit', 'id': 'a', 'readyAt': 8},
                        {'op': 'poll', 'now': 5, 'k': 1},
                        {'op': 'poll', 'now': 8, 'k': 1},
                        {'op': 'retry', 'id': 'a', 'readyAt': 9},
                        {'op': 'cancel', 'id': 'a'},
                        {'op': 'poll', 'now': 9, 'k': 1}]}
        expected = {'polls': [[], ['a'], []]}
        self.assertEqual(expected, run(request))

    def test_retry_gets_a_new_admission_position(self):
        request = {'operations': [{'op': 'submit', 'id': 'a'},
                        {'op': 'poll', 'now': 1, 'k': 1},
                        {'op': 'submit', 'id': 'b'},
                        {'op': 'retry', 'id': 'a', 'readyAt': 2},
                        {'op': 'retry', 'id': 'a', 'readyAt': 4},
                        {'op': 'poll', 'now': 2, 'k': 2}]}
        expected = {'polls': [['a'], ['b', 'a']]}
        self.assertEqual(expected, run(request))
