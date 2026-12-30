"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceSerializationErrors.homeAutomationDeviceSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceSerializationError
    target = HomeAutomationDeviceTarget()
    mothers = (ClassSerializationError, HomeAutomationDeviceError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceSerializationError",
        "event": "home automation device serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device serialization error",
        "classDescription": "class contained all basic information/functinality of all home automation device serialization error of the core"
    }
