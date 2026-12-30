"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceOperationEvent
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device operation event",
        "classDescription": "class contained all basic information/functinality of all home automation device operation event of the core"
    }
