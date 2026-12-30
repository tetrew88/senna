"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomFloorChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomFloorChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomFloorChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomFloorChanged
    target = RoomTarget()
    mothers = (RoomOperationEvent,)
    defaultValues = {
        "placeAction": "changeFloor",
        "placeAttributeName": "roomFloor",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationEvent",
        "event": "room floor changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room floor changed event",
        "classDescription": "class contained all basic information/functinality of a room floor changed event"
    }