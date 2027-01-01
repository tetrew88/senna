"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistorySerializationEvents.measureHistorySerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistorySerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistorySerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistorySerializationEvent
    target = MeasureHistoryTarget()
    mothers = (ClassSerializationEvent, MeasureHistoryEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureHistorySerializationEvent",
        "event": "measure history serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history serialization event",
        "classDescription": "class contained all basic information/functinality of a measure history serialization event"
    }
