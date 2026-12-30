"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceTurnedOn import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceTurnedOn_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceTurnedOn

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceTurnedOn
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "turnOn",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device turned on",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device turned on event",
        "classDescription": "class contained all basic information/functinality of a home automation device turned on event"
    }
