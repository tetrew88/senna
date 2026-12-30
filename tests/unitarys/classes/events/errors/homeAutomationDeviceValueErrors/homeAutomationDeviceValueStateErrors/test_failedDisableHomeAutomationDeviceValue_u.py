"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedDisableHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "failed disable home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed disable home automation device value error"
    }
