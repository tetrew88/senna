"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.invalidLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidLogFileChecksum
    target = LogFileTarget()
