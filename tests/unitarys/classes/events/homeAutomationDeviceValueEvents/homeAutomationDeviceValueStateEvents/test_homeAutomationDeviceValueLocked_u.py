"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueLocked
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceValueStateEvent",
        "event": "home automation device value locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value locked event",
        "classDescription": "class contained all basic information/functinality of a home automation device value locked event"
    }
