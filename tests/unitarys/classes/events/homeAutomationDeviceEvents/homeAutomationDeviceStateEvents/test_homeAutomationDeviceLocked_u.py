"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceLocked
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceStateEvent",
        "event": "home automation device locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device locked event",
        "classDescription": "class contained all basic information/functinality of a home automation device locked event"
    }
