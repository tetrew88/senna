"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.failedRequestHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRequestHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRequestHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRequestHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueOperationError,)
    defaultValues = {
        "homeAutomationDeviceValueAction": "request",
        "oldValue": None,
        "newValue": None,
        "eventType": "homeAutomationDeviceValueOperationError",
        "event": "failed request home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed request home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed request home automation device value error"
    }
