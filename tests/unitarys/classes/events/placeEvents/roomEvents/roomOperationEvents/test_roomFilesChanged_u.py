"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomFilesChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomFilesChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomFilesChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomFilesChanged
    target = RoomTarget()
    mothers = (PlaceFilesChanged, RoomOperationEvent)
    defaultValues = {
        "placeAction": "changeFiles",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationEvent",
        "event": "room files changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room files changed event",
        "classDescription": "class contained all basic information/functinality of a room files changed event"
    }