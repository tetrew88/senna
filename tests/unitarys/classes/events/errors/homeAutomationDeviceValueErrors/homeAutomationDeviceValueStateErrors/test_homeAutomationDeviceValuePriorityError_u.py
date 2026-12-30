"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValuePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValuePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValuePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValuePriorityError
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "home automation device value priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation device value priority error",
        "classDescription": "class contained all basic information/functinality of a home automation device value priority error"
    }
