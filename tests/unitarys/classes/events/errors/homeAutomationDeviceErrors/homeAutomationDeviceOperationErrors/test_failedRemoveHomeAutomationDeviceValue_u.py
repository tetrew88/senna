"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedRemoveHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveHomeAutomationDeviceValue
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationError,)
    defaultValues = {
        "homeAutomationDeviceAction": "removeValue",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationError",
        "event": "failed remove home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed remove home automation device value error"
    }
