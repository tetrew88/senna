"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomMetadataEvent
    target = RoomTarget()
    mothers = (PlaceMetadataEvent, RoomEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "roomMetadataEvent",
        "event": "room metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room metadata event",
        "classDescription": "class contained all basic information/functinality of a room metadata event"
    }