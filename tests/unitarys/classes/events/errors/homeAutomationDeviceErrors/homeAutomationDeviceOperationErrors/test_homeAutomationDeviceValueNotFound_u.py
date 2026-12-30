"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceValueNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueNotFound
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationError,)
    defaultValues = {
        "homeAutomationDeviceAction": "searchValue",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationError",
        "event": "home automation device value not found",
        "eventCode": CODE_NOT_FOUND,
        "eventLevel": 2,
        "description": "instance of home automation device value not found error",
        "classDescription": "class contained all basic information/functinality of a home automation device value not found error"
    }
