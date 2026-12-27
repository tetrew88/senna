"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.failedCheckLogFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckLogFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckLogFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckLogFileEquality
    target = LogFileTarget()
