"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.measureHistoryToolEvents.measureHistoryToolEvent import *
from classes.tools.measureHistoryTools.measureHistoryTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryToolEvent
    target = ToolTarget(MeasureHistoryTool)
