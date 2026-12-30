"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomUnlocked
    target = RoomTarget()
    mothers = (PlaceUnlocked, RoomStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "roomStateEvent",
        "event": "room unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room unlocked event",
        "classDescription": "class contained all basic information/functinality of a room unlocked event"
    }