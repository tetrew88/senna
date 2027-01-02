"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeComparisonEvents.childModeEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeEqualityChecked
    target = ChildModeTarget()
