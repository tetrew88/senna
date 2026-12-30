"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomLocked
    target = RoomTarget()
    mothers = (PlaceLocked, RoomStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "roomStateEvent",
        "event": "room locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room locked event",
        "classDescription": "class contained all basic information/functinality of a room locked event"
    }