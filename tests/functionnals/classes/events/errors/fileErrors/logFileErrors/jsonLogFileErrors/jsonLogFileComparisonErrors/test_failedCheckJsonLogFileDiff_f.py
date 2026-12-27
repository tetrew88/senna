"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.failedCheckJsonLogFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonLogFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonLogFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonLogFileDiff
    target = JsonLogFileTarget()
