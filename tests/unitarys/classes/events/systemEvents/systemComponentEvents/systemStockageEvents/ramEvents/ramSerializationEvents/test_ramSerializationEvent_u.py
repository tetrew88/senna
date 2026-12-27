"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamSerializationEvent
    target = RamTarget()
    mothers = (SystemStockageSerializationEvent, RamEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "ramSerializationEvent",
        "event": "ram serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram serialization event",
        "classDescription": "class contained all basic information/functinality of a ram serialization event"
    }
