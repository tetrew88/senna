"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.failedCheckLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckLogFileChecksum
    target = LogFileTarget()
