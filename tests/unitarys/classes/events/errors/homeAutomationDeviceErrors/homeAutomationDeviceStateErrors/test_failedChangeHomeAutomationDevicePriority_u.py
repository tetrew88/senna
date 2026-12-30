"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedChangeHomeAutomationDevicePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHomeAutomationDevicePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHomeAutomationDevicePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHomeAutomationDevicePriority
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "homeAutomationDeviceStateError",
        "event": "failed change home automation device priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change home automation device priority error",
        "classDescription": "class contained all basic information/functinality of a failed change home automation device priority error"
    }
