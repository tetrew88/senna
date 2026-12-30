"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueOperationError
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueOperationEvent, HomeAutomationDeviceValueError)
    defaultValues = {
        "homeAutomationDeviceValueAction": "",
        "oldValue": None,
        "newValue": None,
        "eventType": "homeAutomationDeviceValueOperationError",
        "event": "home automation device value operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value operation error",
        "classDescription": "class contained all basic information/functinality of all home automation device value operation error of the core"
    }
