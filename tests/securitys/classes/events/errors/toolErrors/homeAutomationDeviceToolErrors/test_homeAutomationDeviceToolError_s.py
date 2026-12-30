"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.homeAutomationDeviceToolErrors.homeAutomationDeviceToolError import *
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceToolError
    target = ToolTarget(HomeAutomationDeviceTool)
