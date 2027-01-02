"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeComparisonEvents.childModeComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeComparisonEvent
    target = ChildModeTarget()
