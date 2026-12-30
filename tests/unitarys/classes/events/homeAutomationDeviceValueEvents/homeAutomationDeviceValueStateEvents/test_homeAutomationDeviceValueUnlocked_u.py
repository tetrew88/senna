"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueUnlocked
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceValueStateEvent",
        "event": "home automation device value unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value unlocked event",
        "classDescription": "class contained all basic information/functinality of a home automation device value unlocked event"
    }
