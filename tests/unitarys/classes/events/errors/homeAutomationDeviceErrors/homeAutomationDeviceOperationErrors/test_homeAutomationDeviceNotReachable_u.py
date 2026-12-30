"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceNotReachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceNotReachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceNotReachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceNotReachable
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationError,)
    defaultValues = {
        "homeAutomationDeviceAction": "sendOrder",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationError",
        "event": "home automation device not reachable",
        "eventCode": CODE_TIMEOUT,
        "eventLevel": 2,
        "description": "instance of home automation device not reachable error",
        "classDescription": "class contained all basic information/functinality of a home automation device not reachable error"
    }
