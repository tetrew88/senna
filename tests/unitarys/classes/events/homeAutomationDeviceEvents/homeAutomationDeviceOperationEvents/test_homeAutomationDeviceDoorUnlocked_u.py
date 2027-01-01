"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDoorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceDoorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceDoorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceDoorUnlocked
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "unlockDoor",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device door unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device door unlocked event",
        "classDescription": "class contained all basic information/functinality of a home automation device door unlocked event"
    }
