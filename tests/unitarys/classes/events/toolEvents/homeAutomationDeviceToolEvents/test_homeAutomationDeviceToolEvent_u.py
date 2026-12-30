"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.homeAutomationDeviceToolEvents.homeAutomationDeviceToolEvent import *
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceToolEvent
    target = ToolTarget(HomeAutomationDeviceTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "",
        "eventType": "homeAutomationDeviceToolEvent",
        "event": "home automation device tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device tool event",
        "classDescription": "class contained all basic information/functinality of all home automation device tool event of the core"
    }
