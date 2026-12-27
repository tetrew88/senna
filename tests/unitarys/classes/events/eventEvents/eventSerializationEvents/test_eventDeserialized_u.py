"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventDeserialized
    target = EventTarget()
    mothers = (EventSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventSerializationEvent",
        "event": "event deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event deserialized event",
        "classDescription": "class contained all basic information/functinality of an event deserialized event"
    }
