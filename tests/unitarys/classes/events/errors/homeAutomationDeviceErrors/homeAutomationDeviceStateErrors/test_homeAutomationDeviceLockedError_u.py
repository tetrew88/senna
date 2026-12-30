"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceLockedError
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceStateError",
        "event": "home automation device locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of home automation device locked error",
        "classDescription": "class contained all basic information/functinality of a home automation device locked error"
    }
