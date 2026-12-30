"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomSerializationEvents.roomSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomSerialized
    target = RoomTarget()
    mothers = (PlaceSerialized, RoomSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "roomSerializationEvent",
        "event": "room serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room serialized event",
        "classDescription": "class contained all basic information/functinality of a room serialized event"
    }