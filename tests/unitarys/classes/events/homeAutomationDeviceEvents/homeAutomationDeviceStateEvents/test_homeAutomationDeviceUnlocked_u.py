"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceUnlocked
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceStateEvent",
        "event": "home automation device unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device unlocked event",
        "classDescription": "class contained all basic information/functinality of a home automation device unlocked event"
    }
