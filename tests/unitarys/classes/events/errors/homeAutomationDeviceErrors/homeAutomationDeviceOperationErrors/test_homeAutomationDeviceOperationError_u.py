"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceOperationError
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent, HomeAutomationDeviceError)
    defaultValues = {
        "homeAutomationDeviceAction": "",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationError",
        "event": "home automation device operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device operation error",
        "classDescription": "class contained all basic information/functinality of all home automation device operation error of the core"
    }
