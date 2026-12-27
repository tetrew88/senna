"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_classDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassDiffChecked
    target = MainClassTarget()
