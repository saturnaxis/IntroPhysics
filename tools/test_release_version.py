import re
import unittest
from release_version import VERSION_PATTERN

class ReleaseVersionTests(unittest.TestCase):
    def test_bounded_suffixes(self):
        for version in ('1.1.08', '1.1.09.08.05', '1.1.09.08.05.01'):
            self.assertIsNotNone(re.fullmatch(VERSION_PATTERN, version))
        for version in ('1.1.09.08.05.01.02', '1.15.00', '1.1.09.8', '1.1.09.08.05.x'):
            self.assertIsNone(re.fullmatch(VERSION_PATTERN, version))
