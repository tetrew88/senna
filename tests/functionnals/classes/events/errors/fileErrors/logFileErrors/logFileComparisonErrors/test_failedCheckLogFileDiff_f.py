"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.failedCheckLogFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckLogFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckLogFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckLogFileDiff
    target = LogFileTarget()
