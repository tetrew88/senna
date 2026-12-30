"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDevicePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDevicePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDevicePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDevicePriorityError
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "homeAutomationDeviceStateError",
        "event": "home automation device priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation device priority error",
        "classDescription": "class contained all basic information/functinality of a home automation device priority error"
    }
