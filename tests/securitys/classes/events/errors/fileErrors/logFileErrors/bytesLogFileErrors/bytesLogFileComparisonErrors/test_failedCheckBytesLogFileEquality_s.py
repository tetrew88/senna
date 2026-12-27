"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.failedCheckBytesLogFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesLogFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesLogFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesLogFileEquality
    target = BytesLogFileTarget()
