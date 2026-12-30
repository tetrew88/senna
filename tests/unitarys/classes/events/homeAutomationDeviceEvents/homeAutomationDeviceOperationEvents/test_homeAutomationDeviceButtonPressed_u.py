"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceButtonPressed import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceButtonPressed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceButtonPressed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceButtonPressed
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "pressButton",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device button pressed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device button pressed event",
        "classDescription": "class contained all basic information/functinality of a home automation device button pressed event"
    }
