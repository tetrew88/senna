"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueLockedError
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "home automation device value locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of home automation device value locked error",
        "classDescription": "class contained all basic information/functinality of a home automation device value locked error"
    }
