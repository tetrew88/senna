"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.systemToolEvent import *
from classes.tools.systemTools.systemTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemToolEvent
    target = ToolTarget(SystemTool)
