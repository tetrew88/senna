"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueSerializationErrors.homeAutomationDeviceValueSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueSerializationError
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassSerializationError, HomeAutomationDeviceValueError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceValueSerializationError",
        "event": "home automation device value serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device value serialization error",
        "classDescription": "class contained all basic information/functinality of all home automation device value serialization error of the core"
    }
