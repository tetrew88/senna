"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.failedCheckJsonLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonLogFileChecksum
    target = JsonLogFileTarget()
