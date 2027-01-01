"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busSerializationEvents.busSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_busSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusSerializationEvent
    target = BusTarget()
    mothers = (ClassSerializationEvent, BusEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "busSerializationEvent",
        "event": "bus serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus serialization event",
        "classDescription": "class contained all basic information/functinality of a bus serialization event"
    }
