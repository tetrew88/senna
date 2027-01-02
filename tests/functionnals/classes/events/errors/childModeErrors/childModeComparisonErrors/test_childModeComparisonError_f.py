"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.childModeComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeComparisonError
    target = ChildModeTarget()
