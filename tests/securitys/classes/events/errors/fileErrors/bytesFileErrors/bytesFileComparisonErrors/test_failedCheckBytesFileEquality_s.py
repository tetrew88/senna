"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.failedCheckBytesFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesFileEquality
    target = BytesFileTarget()
