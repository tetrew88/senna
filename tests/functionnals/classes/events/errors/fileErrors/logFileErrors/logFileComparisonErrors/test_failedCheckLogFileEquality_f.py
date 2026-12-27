"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.failedCheckLogFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckLogFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckLogFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckLogFileEquality
    target = LogFileTarget()
