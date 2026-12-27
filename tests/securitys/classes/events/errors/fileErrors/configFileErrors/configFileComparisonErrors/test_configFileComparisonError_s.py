"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.configFileComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileComparisonError
    target = ConfigFileTarget()
