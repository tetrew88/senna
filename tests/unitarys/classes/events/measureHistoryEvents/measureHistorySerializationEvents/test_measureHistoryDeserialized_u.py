"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistorySerializationEvents.measureHistoryDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryDeserialized
    target = MeasureHistoryTarget()
    mothers = (MeasureHistorySerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureHistorySerializationEvent",
        "event": "measure history deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history deserialized event",
        "classDescription": "class contained all basic information/functinality of a measure history deserialized event"
    }
