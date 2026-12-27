"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.timeToolEvents.timeToolEvent import *
from classes.tools.timeTools.timeTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_timeToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimeToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimeToolEvent
    target = ToolTarget(TimeTool)
