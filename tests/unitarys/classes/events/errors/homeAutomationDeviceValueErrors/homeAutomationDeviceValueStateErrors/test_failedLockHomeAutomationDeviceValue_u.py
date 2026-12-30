"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedLockHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "failed lock home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed lock home automation device value error"
    }
