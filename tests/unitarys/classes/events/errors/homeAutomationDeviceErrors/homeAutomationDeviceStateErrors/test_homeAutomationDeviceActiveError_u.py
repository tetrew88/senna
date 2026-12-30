"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceActiveError
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceStateError",
        "event": "home automation device active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation device active error",
        "classDescription": "class contained all basic information/functinality of a home automation device active error"
    }
