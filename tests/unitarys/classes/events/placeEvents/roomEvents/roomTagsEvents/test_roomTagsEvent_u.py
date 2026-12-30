"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomTagsEvents.roomTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomTagsEvent
    target = RoomTarget()
    mothers = (PlaceTagsEvent, RoomEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "roomTagsEvent",
        "event": "room tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room tags event",
        "classDescription": "class contained all basic information/functinality of a room tags event"
    }