"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceReadOnlyError
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceStateError",
        "event": "home automation device read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation device read only error",
        "classDescription": "class contained all basic information/functinality of a home automation device read only error"
    }
