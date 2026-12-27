"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventSerializationEvent
    target = EventTarget()
    mothers = (ClassSerializationEvent, EventEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventSerializationEvent",
        "event": "event serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event serialization event",
        "classDescription": "class contained all basic information/functinality of an event serialization event"
    }
