"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceNotFound
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationError,)
    defaultValues = {
        "homeAutomationDeviceAction": "search",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationError",
        "event": "home automation device not found",
        "eventCode": CODE_NOT_FOUND,
        "eventLevel": 2,
        "description": "instance of home automation device not found error",
        "classDescription": "class contained all basic information/functinality of a home automation device not found error"
    }
