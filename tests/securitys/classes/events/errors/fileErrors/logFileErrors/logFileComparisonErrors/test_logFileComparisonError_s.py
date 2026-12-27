"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.logFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileComparisonError
    target = LogFileTarget()
