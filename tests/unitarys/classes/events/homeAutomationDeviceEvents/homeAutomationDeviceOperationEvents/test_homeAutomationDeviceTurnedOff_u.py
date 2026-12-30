"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceTurnedOff import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceTurnedOff_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceTurnedOff

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceTurnedOff
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "turnOff",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device turned off",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device turned off event",
        "classDescription": "class contained all basic information/functinality of a home automation device turned off event"
    }
