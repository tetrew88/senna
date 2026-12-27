"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventSerialized
    target = EventTarget()
    mothers = (EventSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventSerializationEvent",
        "event": "event serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event serialized event",
        "classDescription": "class contained all basic information/functinality of an event serialized event"
    }
