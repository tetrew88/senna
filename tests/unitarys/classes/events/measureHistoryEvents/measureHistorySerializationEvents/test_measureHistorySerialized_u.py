"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistorySerializationEvents.measureHistorySerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistorySerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistorySerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistorySerialized
    target = MeasureHistoryTarget()
    mothers = (MeasureHistorySerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureHistorySerializationEvent",
        "event": "measure history serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history serialized event",
        "classDescription": "class contained all basic information/functinality of a measure history serialized event"
    }
