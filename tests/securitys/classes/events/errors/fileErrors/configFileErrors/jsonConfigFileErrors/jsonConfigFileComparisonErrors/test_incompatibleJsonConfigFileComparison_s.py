"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.incompatibleJsonConfigFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleJsonConfigFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleJsonConfigFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleJsonConfigFileComparison
    target = JsonConfigFileTarget()
