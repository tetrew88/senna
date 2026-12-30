"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.homeAutomationDeviceToolErrors.homeAutomationDeviceToolError import *
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceToolError
    target = ToolTarget(HomeAutomationDeviceTool)
