"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomSerializationEvents.roomDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomDeserialized
    target = RoomTarget()
    mothers = (PlaceDeserialized, RoomSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "roomSerializationEvent",
        "event": "room deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room deserialized event",
        "classDescription": "class contained all basic information/functinality of a room deserialized event"
    }