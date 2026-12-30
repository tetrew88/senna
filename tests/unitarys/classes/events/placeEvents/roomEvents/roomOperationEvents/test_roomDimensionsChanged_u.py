"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomDimensionsChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomDimensionsChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomDimensionsChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomDimensionsChanged
    target = RoomTarget()
    mothers = (PlaceDimensionsChanged, RoomOperationEvent)
    defaultValues = {
        "placeAction": "changeDimensions",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationEvent",
        "event": "room dimensions changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room dimensions changed event",
        "classDescription": "class contained all basic information/functinality of a room dimensions changed event"
    }