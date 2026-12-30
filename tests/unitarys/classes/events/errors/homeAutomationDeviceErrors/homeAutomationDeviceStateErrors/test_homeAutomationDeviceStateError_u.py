"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceStateError
    target = HomeAutomationDeviceTarget()
    mothers = (ClassStateError, HomeAutomationDeviceError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceStateError",
        "event": "home automation device state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device state error",
        "classDescription": "class contained all basic information/functinality of all home automation device state error of the core"
    }
