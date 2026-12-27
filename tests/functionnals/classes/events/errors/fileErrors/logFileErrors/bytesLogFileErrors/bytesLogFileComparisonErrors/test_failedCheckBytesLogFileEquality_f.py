"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.failedCheckBytesLogFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesLogFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesLogFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBytesLogFileEquality
    target = BytesLogFileTarget()
