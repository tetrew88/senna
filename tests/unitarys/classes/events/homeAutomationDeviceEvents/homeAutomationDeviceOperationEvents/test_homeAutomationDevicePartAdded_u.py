"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDevicePartAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDevicePartAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDevicePartAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDevicePartAdded
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "addPart",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device part added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device part added event",
        "classDescription": "class contained all basic information/functinality of a home automation device part added event"
    }
