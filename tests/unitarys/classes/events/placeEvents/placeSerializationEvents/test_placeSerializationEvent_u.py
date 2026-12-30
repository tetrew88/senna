"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeSerializationEvents.placeSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceSerializationEvent
    target = PlaceTarget()
    mothers = (ClassSerializationEvent, PlaceEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeSerializationEvent",
        "event": "place serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place serialization event",
        "classDescription": "class contained all basic information/functinality of a place serialization event"
    }