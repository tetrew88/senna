"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_classEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassEqualityChecked
    target = MainClassTarget()
