"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedDisableHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceStateError",
        "event": "failed disable home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed disable home automation device error"
    }
