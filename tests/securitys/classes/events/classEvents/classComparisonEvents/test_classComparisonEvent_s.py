"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_classComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassComparisonEvent
    target = MainClassTarget()
