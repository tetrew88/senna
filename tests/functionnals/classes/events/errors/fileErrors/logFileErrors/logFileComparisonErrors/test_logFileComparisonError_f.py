"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.logFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileComparisonError
    target = LogFileTarget()
