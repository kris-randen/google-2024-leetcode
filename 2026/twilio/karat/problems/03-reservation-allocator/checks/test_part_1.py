import unittest

from service import run


class Part1Checks(unittest.TestCase):
    def test_touching_jobs_reuse_a_worker(self):
        request = {'jobs': [{'id': 'b', 'start': 3, 'end': 5},
                  {'id': 'a', 'start': 0, 'end': 3}]}
        expected = {'assignments': {'a': 'general:1', 'b': 'general:1'}, 'rejected': []}
        self.assertEqual(expected, run(request))

    def test_simultaneous_starts_use_job_id_ordering(self):
        request = {'jobs': [{'id': 'b', 'start': 0, 'end': 5},
                  {'id': 'a', 'start': 0, 'end': 6}]}
        expected = {'assignments': {'a': 'general:1', 'b': 'general:2'}, 'rejected': []}
        self.assertEqual(expected, run(request))
