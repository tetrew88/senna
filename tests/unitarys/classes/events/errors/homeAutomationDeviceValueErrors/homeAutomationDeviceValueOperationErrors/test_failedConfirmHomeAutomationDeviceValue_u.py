"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.failedConfirmHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedConfirmHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedConfirmHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedConfirmHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueOperationError,)
    defaultValues = {
        "homeAutomationDeviceValueAction": "confirm",
        "oldValue": None,
        "newValue": None,
        "eventType": "homeAutomationDeviceValueOperationError",
        "event": "failed confirm home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed confirm home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed confirm home automation device value error"
    }
