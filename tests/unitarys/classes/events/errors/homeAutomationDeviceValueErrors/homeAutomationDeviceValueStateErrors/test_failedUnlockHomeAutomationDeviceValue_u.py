"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedUnlockHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "failed unlock home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed unlock home automation device value error"
    }
