"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.incompatibleChildModeComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleChildModeComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleChildModeComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleChildModeComparison
    target = ChildModeTarget()
