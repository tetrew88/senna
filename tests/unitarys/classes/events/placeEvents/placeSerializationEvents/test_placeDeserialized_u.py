"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeSerializationEvents.placeDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceDeserialized
    target = PlaceTarget()
    mothers = (PlaceSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeSerializationEvent",
        "event": "place deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place deserialized event",
        "classDescription": "class contained all basic information/functinality of a place deserialized event"
    }