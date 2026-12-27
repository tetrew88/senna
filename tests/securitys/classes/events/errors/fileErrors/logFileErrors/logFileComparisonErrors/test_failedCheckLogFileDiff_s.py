"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.failedCheckLogFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckLogFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckLogFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckLogFileDiff
    target = LogFileTarget()
