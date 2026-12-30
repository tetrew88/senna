"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueNotWritable import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueNotWritable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueNotWritable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueNotWritable
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueOperationError,)
    defaultValues = {
        "homeAutomationDeviceValueAction": "request",
        "oldValue": None,
        "newValue": None,
        "eventType": "homeAutomationDeviceValueOperationError",
        "event": "home automation device value not writable",
        "eventCode": CODE_ACCESS_DENIED,
        "eventLevel": 2,
        "description": "instance of home automation device value not writable error",
        "classDescription": "class contained all basic information/functinality of a home automation device value not writable error"
    }
