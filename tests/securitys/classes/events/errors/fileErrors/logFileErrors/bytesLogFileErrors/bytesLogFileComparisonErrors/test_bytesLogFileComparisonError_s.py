"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.bytesLogFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileComparisonError
    target = BytesLogFileTarget()
