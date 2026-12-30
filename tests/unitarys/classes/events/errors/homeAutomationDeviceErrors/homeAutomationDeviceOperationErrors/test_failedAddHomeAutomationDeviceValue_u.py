"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedAddHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddHomeAutomationDeviceValue
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationError,)
    defaultValues = {
        "homeAutomationDeviceAction": "addValue",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationError",
        "event": "failed add home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed add home automation device value error"
    }
