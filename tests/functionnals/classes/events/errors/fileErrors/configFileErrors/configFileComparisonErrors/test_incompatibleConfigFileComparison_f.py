"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.incompatibleConfigFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleConfigFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleConfigFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleConfigFileComparison
    target = ConfigFileTarget()
