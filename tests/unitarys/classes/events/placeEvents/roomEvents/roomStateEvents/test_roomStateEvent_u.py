"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomStateEvent
    target = RoomTarget()
    mothers = (PlaceStateEvent, RoomEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "roomStateEvent",
        "event": "room state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room state event",
        "classDescription": "class contained all basic information/functinality of a room state event"
    }