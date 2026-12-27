"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_classComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassComparisonEvent
    target = MainClassTarget()
