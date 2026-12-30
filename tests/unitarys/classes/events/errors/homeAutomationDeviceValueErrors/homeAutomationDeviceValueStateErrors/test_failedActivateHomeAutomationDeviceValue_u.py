"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedActivateHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "failed activate home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed activate home automation device value error"
    }
