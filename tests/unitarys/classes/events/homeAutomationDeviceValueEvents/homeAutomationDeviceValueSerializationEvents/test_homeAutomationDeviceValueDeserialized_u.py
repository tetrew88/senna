"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueSerializationEvents.homeAutomationDeviceValueDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueDeserialized
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceValueSerializationEvent",
        "event": "home automation device value deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value deserialized event",
        "classDescription": "class contained all basic information/functinality of a home automation device value deserialized event"
    }
