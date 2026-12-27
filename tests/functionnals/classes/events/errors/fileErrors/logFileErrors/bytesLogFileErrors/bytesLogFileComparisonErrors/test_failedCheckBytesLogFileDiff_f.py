"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.failedCheckBytesLogFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesLogFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesLogFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBytesLogFileDiff
    target = BytesLogFileTarget()
