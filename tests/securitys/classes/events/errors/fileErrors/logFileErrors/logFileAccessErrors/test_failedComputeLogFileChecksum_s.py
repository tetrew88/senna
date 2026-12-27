"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.failedComputeLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeLogFileChecksum
    target = LogFileTarget()
