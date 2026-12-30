"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueRequestExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueRequestExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueRequestExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueRequestExpired
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueOperationError,)
    defaultValues = {
        "homeAutomationDeviceValueAction": "request",
        "oldValue": None,
        "newValue": None,
        "eventType": "homeAutomationDeviceValueOperationError",
        "event": "home automation device value request expired",
        "eventCode": CODE_TIMEOUT,
        "eventLevel": 2,
        "description": "instance of home automation device value request expired error",
        "classDescription": "class contained all basic information/functinality of a home automation device value request expired error"
    }
