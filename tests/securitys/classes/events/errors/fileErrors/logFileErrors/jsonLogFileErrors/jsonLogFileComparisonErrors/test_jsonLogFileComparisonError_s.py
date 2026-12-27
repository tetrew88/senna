"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.jsonLogFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileComparisonError
    target = JsonLogFileTarget()
