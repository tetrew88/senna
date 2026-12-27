"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.configFileComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileComparisonError
    target = ConfigFileTarget()
