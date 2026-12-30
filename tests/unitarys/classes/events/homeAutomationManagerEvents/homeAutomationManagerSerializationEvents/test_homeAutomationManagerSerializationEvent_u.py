"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerSerializationEvents.homeAutomationManagerSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerSerializationEvent
    target = HomeAutomationManagerTarget()
    mothers = (ClassSerializationEvent, HomeAutomationManagerEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationManagerSerializationEvent",
        "event": "home automation manager serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager serialization event",
        "classDescription": "class contained all basic information/functinality of a home automation manager serialization event"
    }