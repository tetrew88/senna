"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.failedCheckJsonLogFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonLogFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonLogFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonLogFileDiff
    target = JsonLogFileTarget()
