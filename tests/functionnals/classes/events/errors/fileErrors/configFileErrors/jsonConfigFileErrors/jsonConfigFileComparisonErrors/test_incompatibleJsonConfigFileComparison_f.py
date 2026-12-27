"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.incompatibleJsonConfigFileComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleJsonConfigFileComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleJsonConfigFileComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleJsonConfigFileComparison
    target = JsonConfigFileTarget()
