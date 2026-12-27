"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.failedCheckBytesFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesFileDiff
    target = BytesFileTarget()
