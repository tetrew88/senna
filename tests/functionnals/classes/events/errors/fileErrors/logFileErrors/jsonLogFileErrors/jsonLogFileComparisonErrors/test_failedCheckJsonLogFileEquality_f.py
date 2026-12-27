"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.failedCheckJsonLogFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonLogFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonLogFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonLogFileEquality
    target = JsonLogFileTarget()
