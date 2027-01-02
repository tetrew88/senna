"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.incompatibleChildModeComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleChildModeComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleChildModeComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleChildModeComparison
    target = ChildModeTarget()
