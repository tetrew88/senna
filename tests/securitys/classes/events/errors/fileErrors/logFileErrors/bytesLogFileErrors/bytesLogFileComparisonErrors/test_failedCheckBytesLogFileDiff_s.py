"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.failedCheckBytesLogFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesLogFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesLogFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesLogFileDiff
    target = BytesLogFileTarget()
