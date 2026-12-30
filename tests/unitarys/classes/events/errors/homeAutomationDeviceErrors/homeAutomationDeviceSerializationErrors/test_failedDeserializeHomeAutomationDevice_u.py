"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceSerializationErrors.failedDeserializeHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceSerializationError",
        "event": "failed deserialize home automation device",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize home automation device error"
    }
