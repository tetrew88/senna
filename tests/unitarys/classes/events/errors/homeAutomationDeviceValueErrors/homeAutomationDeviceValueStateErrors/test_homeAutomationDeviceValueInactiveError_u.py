"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueInactiveError
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "home automation device value inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation device value inactive error",
        "classDescription": "class contained all basic information/functinality of a home automation device value inactive error"
    }
