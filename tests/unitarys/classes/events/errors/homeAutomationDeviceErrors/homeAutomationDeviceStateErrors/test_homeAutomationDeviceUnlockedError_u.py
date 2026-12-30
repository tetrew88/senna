"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceUnlockedError
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceStateError",
        "event": "home automation device unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation device unlocked error",
        "classDescription": "class contained all basic information/functinality of a home automation device unlocked error"
    }
