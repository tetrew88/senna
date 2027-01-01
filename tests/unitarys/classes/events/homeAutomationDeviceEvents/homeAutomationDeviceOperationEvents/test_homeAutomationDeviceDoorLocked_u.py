"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDoorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceDoorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceDoorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceDoorLocked
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "lockDoor",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device door locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device door locked event",
        "classDescription": "class contained all basic information/functinality of a home automation device door locked event"
    }
