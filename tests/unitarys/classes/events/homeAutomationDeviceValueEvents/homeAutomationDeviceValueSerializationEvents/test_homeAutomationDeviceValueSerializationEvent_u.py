"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueSerializationEvents.homeAutomationDeviceValueSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueSerializationEvent
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassSerializationEvent, HomeAutomationDeviceValueEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceValueSerializationEvent",
        "event": "home automation device value serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value serialization event",
        "classDescription": "class contained all basic information/functinality of a home automation device value serialization event"
    }
