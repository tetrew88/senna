"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.incompatibleJsonFileComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleJsonFileComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleJsonFileComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleJsonFileComparison
    target = JsonFileTarget()
