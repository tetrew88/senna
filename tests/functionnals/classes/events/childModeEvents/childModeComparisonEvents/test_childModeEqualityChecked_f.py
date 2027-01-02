"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeComparisonEvents.childModeEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeEqualityChecked
    target = ChildModeTarget()
