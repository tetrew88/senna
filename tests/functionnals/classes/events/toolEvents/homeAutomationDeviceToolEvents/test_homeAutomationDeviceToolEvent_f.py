"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.homeAutomationDeviceToolEvents.homeAutomationDeviceToolEvent import *
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceToolEvent
    target = ToolTarget(HomeAutomationDeviceTool)
