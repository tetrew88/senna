"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.failedComputeJsonLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeJsonLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeJsonLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeJsonLogFileChecksum
    target = JsonLogFileTarget()
