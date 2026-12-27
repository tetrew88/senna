"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolComparisonEvent
    target = ToolTarget()
