import unittest

from service import run


class Part1Checks(unittest.TestCase):
    def test_poll_returns_up_to_the_requested_batch_size(self):
        request = {'operations': [{'op': 'submit', 'id': 'b'},
                        {'op': 'submit', 'id': 'a'},
                        {'op': 'poll', 'now': 0, 'k': 2},
                        {'op': 'poll', 'now': 0, 'k': 1}]}
        expected = {'polls': [['b', 'a'], []]}
        self.assertEqual(expected, run(request))

    def test_zero_size_poll_keeps_pending_jobs(self):
        request = {'operations': [{'op': 'submit', 'id': 'a'},
                        {'op': 'poll', 'now': 0, 'k': 0},
                        {'op': 'poll', 'now': 0, 'k': 1}]}
        expected = {'polls': [[], ['a']]}
        self.assertEqual(expected, run(request))
