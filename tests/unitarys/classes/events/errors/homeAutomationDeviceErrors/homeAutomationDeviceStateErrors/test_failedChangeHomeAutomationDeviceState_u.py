"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedChangeHomeAutomationDeviceState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHomeAutomationDeviceState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHomeAutomationDeviceState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHomeAutomationDeviceState
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceStateError",
        "event": "failed change home automation device state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change home automation device state error",
        "classDescription": "class contained all basic information/functinality of a failed change home automation device state error"
    }
