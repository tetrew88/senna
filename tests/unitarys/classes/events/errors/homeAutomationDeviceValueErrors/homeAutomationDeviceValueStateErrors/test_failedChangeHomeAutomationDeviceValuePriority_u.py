"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedChangeHomeAutomationDeviceValuePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHomeAutomationDeviceValuePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHomeAutomationDeviceValuePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHomeAutomationDeviceValuePriority
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "failed change home automation device value priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change home automation device value priority error",
        "classDescription": "class contained all basic information/functinality of a failed change home automation device value priority error"
    }
