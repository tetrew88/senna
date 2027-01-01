"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busSerializationEvents.busSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_busSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusSerialized
    target = BusTarget()
    mothers = (BusSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "busSerializationEvent",
        "event": "bus serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus serialized event",
        "classDescription": "class contained all basic information/functinality of a bus serialized event"
    }
