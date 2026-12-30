"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.homeAutomationDeviceToolErrors.homeAutomationDeviceToolError import *
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceToolError
    target = ToolTarget(HomeAutomationDeviceTool)
    mothers = (HomeAutomationDeviceToolEvent, ToolError)
    defaultValues = {
        "homeAutomationDeviceAction": "",
        "eventType": "homeAutomationDeviceToolError",
        "event": "home automation device tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device tool error",
        "classDescription": "class contained all basic information/functinality of all home automation device tool error of the core"
    }
