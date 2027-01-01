"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busSerializationEvents.busDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_busDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusDeserialized
    target = BusTarget()
    mothers = (BusSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "busSerializationEvent",
        "event": "bus deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus deserialized event",
        "classDescription": "class contained all basic information/functinality of a bus deserialized event"
    }
