"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.bytesLogFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileComparisonError
    target = BytesLogFileTarget()
