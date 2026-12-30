"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueSerializationErrors.failedDeserializeHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceValueSerializationError",
        "event": "failed deserialize home automation device value",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize home automation device value error"
    }
