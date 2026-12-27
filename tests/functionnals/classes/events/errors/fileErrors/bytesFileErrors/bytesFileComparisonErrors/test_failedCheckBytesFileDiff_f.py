"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.failedCheckBytesFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBytesFileDiff
    target = BytesFileTarget()
