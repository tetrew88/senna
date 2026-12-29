"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.touchToolEvents.touchToolEvent import *
from classes.tools.touchTools.touchTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_touchToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TouchToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TouchToolEvent
    target = ToolTarget(TouchTool)
