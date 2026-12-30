"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceValueAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueAdded
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "addValue",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device value added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value added event",
        "classDescription": "class contained all basic information/functinality of a home automation device value added event"
    }
