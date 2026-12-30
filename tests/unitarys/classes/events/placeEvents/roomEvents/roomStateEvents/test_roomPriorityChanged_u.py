"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomPriorityChanged
    target = RoomTarget()
    mothers = (PlacePriorityChanged, RoomStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "roomStateEvent",
        "event": "room priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room priority changed event",
        "classDescription": "class contained all basic information/functinality of a room priority changed event"
    }