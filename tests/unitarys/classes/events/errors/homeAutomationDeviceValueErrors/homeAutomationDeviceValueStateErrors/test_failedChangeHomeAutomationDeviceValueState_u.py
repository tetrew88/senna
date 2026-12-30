"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedChangeHomeAutomationDeviceValueState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHomeAutomationDeviceValueState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHomeAutomationDeviceValueState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHomeAutomationDeviceValueState
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "failed change home automation device value state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change home automation device value state error",
        "classDescription": "class contained all basic information/functinality of a failed change home automation device value state error"
    }
