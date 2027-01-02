"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeComparisonEvents.childModeComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeComparisonEvent
    target = ChildModeTarget()
