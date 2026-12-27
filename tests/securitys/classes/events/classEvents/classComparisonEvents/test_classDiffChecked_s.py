"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_classDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassDiffChecked
    target = MainClassTarget()
