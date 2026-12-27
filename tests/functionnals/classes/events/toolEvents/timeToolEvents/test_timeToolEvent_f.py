"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.timeToolEvents.timeToolEvent import *
from classes.tools.timeTools.timeTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_timeToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimeToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimeToolEvent
    target = ToolTarget(TimeTool)
