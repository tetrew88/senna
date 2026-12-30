"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueStateError
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassStateError, HomeAutomationDeviceValueError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "home automation device value state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value state error",
        "classDescription": "class contained all basic information/functinality of all home automation device value state error of the core"
    }
