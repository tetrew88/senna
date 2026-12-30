"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDevicePartRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDevicePartRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDevicePartRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDevicePartRemoved
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "removePart",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device part removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device part removed event",
        "classDescription": "class contained all basic information/functinality of a home automation device part removed event"
    }
