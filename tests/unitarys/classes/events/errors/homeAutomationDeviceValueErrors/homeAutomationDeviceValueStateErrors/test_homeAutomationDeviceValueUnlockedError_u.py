"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueUnlockedError
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "home automation device value unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation device value unlocked error",
        "classDescription": "class contained all basic information/functinality of a home automation device value unlocked error"
    }
