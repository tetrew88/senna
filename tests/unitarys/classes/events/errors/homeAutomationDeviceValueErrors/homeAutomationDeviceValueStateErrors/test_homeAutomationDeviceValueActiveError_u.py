"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueActiveError
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "home automation device value active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation device value active error",
        "classDescription": "class contained all basic information/functinality of a home automation device value active error"
    }
