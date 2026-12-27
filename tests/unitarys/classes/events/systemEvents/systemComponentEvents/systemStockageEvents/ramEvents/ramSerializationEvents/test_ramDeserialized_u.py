"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamDeserialized
    target = RamTarget()
    mothers = (SystemStockageDeserialized, RamSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "ramSerializationEvent",
        "event": "ram deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram deserialized event",
        "classDescription": "class contained all basic information/functinality of a ram deserialized event"
    }
