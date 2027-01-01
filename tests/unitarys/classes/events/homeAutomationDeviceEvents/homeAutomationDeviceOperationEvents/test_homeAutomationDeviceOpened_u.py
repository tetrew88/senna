"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceOpened import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceOpened_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceOpened

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceOpened
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "open",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device opened",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device opened event",
        "classDescription": "class contained all basic information/functinality of a home automation device opened event"
    }
