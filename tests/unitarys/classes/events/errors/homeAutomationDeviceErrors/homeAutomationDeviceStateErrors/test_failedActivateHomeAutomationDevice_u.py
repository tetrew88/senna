"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedActivateHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceStateError",
        "event": "failed activate home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed activate home automation device error"
    }
