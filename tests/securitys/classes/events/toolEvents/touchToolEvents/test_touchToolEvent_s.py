"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.touchToolEvents.touchToolEvent import *
from classes.tools.touchTools.touchTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_touchToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TouchToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TouchToolEvent
    target = ToolTarget(TouchTool)
