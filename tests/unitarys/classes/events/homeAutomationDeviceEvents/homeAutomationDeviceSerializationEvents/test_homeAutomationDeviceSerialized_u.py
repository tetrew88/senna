"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceSerializationEvents.homeAutomationDeviceSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceSerialized
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceSerializationEvent",
        "event": "home automation device serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device serialized event",
        "classDescription": "class contained all basic information/functinality of a home automation device serialized event"
    }
