"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceInactiveError
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceStateError",
        "event": "home automation device inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation device inactive error",
        "classDescription": "class contained all basic information/functinality of a home automation device inactive error"
    }
