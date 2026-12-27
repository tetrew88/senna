"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.incompatibleConfigFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleConfigFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleConfigFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleConfigFileComparison
    target = ConfigFileTarget()
