"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedLockHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceStateError",
        "event": "failed lock home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed lock home automation device error"
    }
