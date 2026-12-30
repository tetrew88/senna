"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomStateChanged
    target = RoomTarget()
    mothers = (PlaceStateChanged, RoomStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "roomStateEvent",
        "event": "room state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room state changed event",
        "classDescription": "class contained all basic information/functinality of a room state changed event"
    }