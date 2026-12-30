"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomEvent
    target = RoomTarget()
    mothers = (PlaceEvent,)
    defaultValues = {
        "eventType": "roomEvent",
        "event": "room event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room event",
        "classDescription": "class contained all basic information/functinality of all room event of the core"
    }