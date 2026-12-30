"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.homeAutomationDeviceToolEvents.homeAutomationDeviceToolEvent import *
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceToolEvent
    target = ToolTarget(HomeAutomationDeviceTool)
