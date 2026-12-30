"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceSerializationErrors.failedSerializeHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceSerializationError",
        "event": "failed serialize home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed serialize home automation device error"
    }
