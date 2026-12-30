"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceSerializationEvents.homeAutomationDeviceDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceDeserialized
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceSerializationEvent",
        "event": "home automation device deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device deserialized event",
        "classDescription": "class contained all basic information/functinality of a home automation device deserialized event"
    }
