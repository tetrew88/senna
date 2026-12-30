"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeSerializationEvents.placeSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceSerialized
    target = PlaceTarget()
    mothers = (PlaceSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeSerializationEvent",
        "event": "place serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place serialized event",
        "classDescription": "class contained all basic information/functinality of a place serialized event"
    }