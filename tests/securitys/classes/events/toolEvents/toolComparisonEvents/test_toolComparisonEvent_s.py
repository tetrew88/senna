"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolComparisonEvent
    target = ToolTarget()
