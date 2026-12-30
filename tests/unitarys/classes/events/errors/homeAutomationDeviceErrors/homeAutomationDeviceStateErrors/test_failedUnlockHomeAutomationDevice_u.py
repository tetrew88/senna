"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedUnlockHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceStateError",
        "event": "failed unlock home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed unlock home automation device error"
    }
