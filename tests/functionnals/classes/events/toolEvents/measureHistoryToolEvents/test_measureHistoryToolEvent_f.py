"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.measureHistoryToolEvents.measureHistoryToolEvent import *
from classes.tools.measureHistoryTools.measureHistoryTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryToolEvent
    target = ToolTarget(MeasureHistoryTool)
