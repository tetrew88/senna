"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.jsonConfigFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileComparisonError
    target = JsonConfigFileTarget()
