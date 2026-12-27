"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.jsonLogFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileComparisonError
    target = JsonLogFileTarget()
