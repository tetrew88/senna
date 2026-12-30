"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceAlreadyExists
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationError,)
    defaultValues = {
        "homeAutomationDeviceAction": "add",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationError",
        "event": "home automation device already exists",
        "eventCode": CODE_CONFLICT,
        "eventLevel": 2,
        "description": "instance of home automation device already exists error",
        "classDescription": "class contained all basic information/functinality of a home automation device already exists error"
    }
