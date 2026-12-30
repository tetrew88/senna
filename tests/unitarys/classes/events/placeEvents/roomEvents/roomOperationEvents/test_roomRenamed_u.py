"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomRenamed
    target = RoomTarget()
    mothers = (PlaceRenamed, RoomOperationEvent)
    defaultValues = {
        "placeAction": "rename",
        "placeAttributeName": "placeName",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationEvent",
        "event": "room renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room renamed event",
        "classDescription": "class contained all basic information/functinality of a room renamed event"
    }