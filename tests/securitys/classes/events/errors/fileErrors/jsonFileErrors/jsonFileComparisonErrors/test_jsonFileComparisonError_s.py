"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.jsonFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileComparisonError
    target = JsonFileTarget()
