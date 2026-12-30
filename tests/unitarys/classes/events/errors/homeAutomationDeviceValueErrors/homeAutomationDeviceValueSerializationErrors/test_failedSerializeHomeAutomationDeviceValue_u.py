"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueSerializationErrors.failedSerializeHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceValueSerializationError",
        "event": "failed serialize home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed serialize home automation device value error"
    }
