"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.failedCheckJsonLogFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonLogFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonLogFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonLogFileEquality
    target = JsonLogFileTarget()
