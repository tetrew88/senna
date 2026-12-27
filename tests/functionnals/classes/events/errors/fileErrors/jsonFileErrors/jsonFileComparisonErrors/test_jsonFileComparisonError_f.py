"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.jsonFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileComparisonError
    target = JsonFileTarget()
