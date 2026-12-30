"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomTypeChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomTypeChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomTypeChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomTypeChanged
    target = RoomTarget()
    mothers = (PlaceTypeChanged, RoomOperationEvent)
    defaultValues = {
        "placeAction": "changeType",
        "placeAttributeName": "placeType",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationEvent",
        "event": "room type changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room type changed event",
        "classDescription": "class contained all basic information/functinality of a room type changed event"
    }