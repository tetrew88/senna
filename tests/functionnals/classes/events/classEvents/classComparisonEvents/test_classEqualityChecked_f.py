"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_classEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassEqualityChecked
    target = MainClassTarget()
