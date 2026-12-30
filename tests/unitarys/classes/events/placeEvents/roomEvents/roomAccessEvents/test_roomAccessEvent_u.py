"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomAccessEvents.roomAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomAccessEvent
    target = RoomTarget()
    mothers = (PlaceAccessEvent, RoomEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "roomAccessEvent",
        "event": "room access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room access event",
        "classDescription": "class contained all basic information/functinality of a room access event"
    }