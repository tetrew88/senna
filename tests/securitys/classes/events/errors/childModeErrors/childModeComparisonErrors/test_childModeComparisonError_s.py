"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.childModeComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeComparisonError
    target = ChildModeTarget()
