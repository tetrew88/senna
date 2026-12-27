"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.jsonConfigFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileComparisonError
    target = JsonConfigFileTarget()
