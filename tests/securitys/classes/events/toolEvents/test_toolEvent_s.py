"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolEvent
    target = ToolTarget()
