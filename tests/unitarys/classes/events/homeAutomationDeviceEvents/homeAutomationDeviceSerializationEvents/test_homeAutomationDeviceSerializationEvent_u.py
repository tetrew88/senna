"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceSerializationEvents.homeAutomationDeviceSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceSerializationEvent
    target = HomeAutomationDeviceTarget()
    mothers = (ClassSerializationEvent, HomeAutomationDeviceEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceSerializationEvent",
        "event": "home automation device serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device serialization event",
        "classDescription": "class contained all basic information/functinality of a home automation device serialization event"
    }
