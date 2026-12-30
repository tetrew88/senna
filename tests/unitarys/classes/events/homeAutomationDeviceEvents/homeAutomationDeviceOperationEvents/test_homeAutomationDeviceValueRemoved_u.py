"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceValueRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueRemoved
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "removeValue",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device value removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value removed event",
        "classDescription": "class contained all basic information/functinality of a home automation device value removed event"
    }
