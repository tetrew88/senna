"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomOperationEvent
    target = RoomTarget()
    mothers = (PlaceOperationEvent, RoomEvent)
    defaultValues = {
        "placeAction": "",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationEvent",
        "event": "room operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room operation event",
        "classDescription": "class contained all basic information/functinality of all room operation event of the core"
    }