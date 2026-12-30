"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueReadOnlyError
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "home automation device value read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation device value read only error",
        "classDescription": "class contained all basic information/functinality of a home automation device value read only error"
    }
