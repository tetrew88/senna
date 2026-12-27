"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.systemToolEvent import *
from classes.tools.systemTools.systemTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemToolEvent
    target = ToolTarget(SystemTool)
