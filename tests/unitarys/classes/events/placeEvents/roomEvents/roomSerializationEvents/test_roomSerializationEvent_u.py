"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomSerializationEvents.roomSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomSerializationEvent
    target = RoomTarget()
    mothers = (PlaceSerializationEvent, RoomEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "roomSerializationEvent",
        "event": "room serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room serialization event",
        "classDescription": "class contained all basic information/functinality of a room serialization event"
    }